"""Lot-level hypotheses from audit_plan.md; measurements are not human verdicts."""
import math
import statistics as st
from collections import Counter
import numpy as np

MIN_N = 8
MIN_FRAMES = 3


def median(values):
    return float(st.median(values)) if values else None


def measure(boxes, ctx):
    """Measure local evidence once. Raw point clouds never enter the public report."""
    from batch_checks import SIZES, base
    groups = {}
    for cls in SIZES:
        group = [b for b in boxes if b['label'] == cls]
        if not group:
            continue
        grounds, offsets, pairs = [], [], []
        box_flags = Counter()
        for b in group:
            ground = ctx.ground_z(b)
            if ground is not None:
                grounds.append((base(b) - ground, b['frame']))
                box_flags['E2'] += abs(base(b) - ground) > .30
            inside = ctx.points_in(b)
            box_flags['E6'] += len(inside) < 5
            bounds = [(lo * .85, hi * 1.15) for lo, hi in SIZES[cls]]
            box_flags['E3'] += any(not lo <= b[k] <= hi for k, (lo, hi) in zip('lwh', bounds))
            if len(inside) >= 20:
                offsets.append((float(np.median(inside[:, 0])) - b['x'],
                                float(np.median(inside[:, 1])) - b['y'], b['frame']))
            if cls == 'Cyclist':
                cars = [o for o in ctx.neighbors(b, 8) if o['label'] == 'Car']
                if cars:
                    car = min(cars, key=lambda o: math.hypot(o['x']-b['x'], o['y']-b['y']))
                    delta = abs((b['yaw'] - car['yaw'] + math.pi) % math.tau - math.pi)
                    pairs.append((delta > math.radians(135), b['frame']))
        off = [median([o[i] for o in offsets]) for i in (0, 1)]
        norm = math.hypot(*off) if offsets else 0
        coherence = (sum(o[0]*off[0] + o[1]*off[1] > .3*norm for o in offsets)/len(offsets)
                     if norm and offsets else 0)
        groups[cls] = dict(
            n=len(group), frames=len({b['frame'] for b in group}),
            median_size={k: median([b[k] for b in group]) for k in 'lwh'},
            outside_size_share=sum(any(not lo <= b[k] <= hi for k, (lo, hi) in zip('lwh', SIZES[cls])) for b in group)/len(group),
            median_base=median([base(b) for b in group]),
            ground_n=len(grounds), ground_frames=len({f for _, f in grounds}),
            median_ground_residual=median([v for v, _ in grounds]),
            ground_positive_share=sum(v > .3 for v, _ in grounds)/len(grounds) if grounds else None,
            ground_negative_share=sum(v < -.3 for v, _ in grounds)/len(grounds) if grounds else None,
            offset_n=len(offsets), offset_frames=len({o[2] for o in offsets}),
            median_xy_offset=off, xy_coherence=coherence,
            yaw_pair_n=len(pairs), yaw_pair_frames=len({f for _, f in pairs}),
            reversed_share=sum(v for v, _ in pairs)/len(pairs) if pairs else None,
            box_flag_counts=dict(box_flags),
            distance_counts={name: sum(lo <= math.hypot(b['x'],b['y']) < hi for b in group)
                             for name, lo, hi in (('lt15',0,15),('15to30',15,30),('30to50',30,50.000001))})
    return groups


def peers(ctx, cls, key=None, min_n=MIN_N):
    result = []
    for name, groups in getattr(ctx, 'peer_measurements', {}).items():
        if name == getattr(ctx, 'lot_name', None):
            continue
        g = groups.get(cls)
        if g and g['n'] >= min_n and (key is None or g.get(key) is not None):
            result.append(g)
    return result


def result(kind, findings, metrics):
    return dict(flag=bool(findings), type=kind if findings else 'L-NONE',
                evidence={'candidates': findings, 'class_metrics': metrics,
                          'status': 'script_candidate_requires_visual_review'})


def base_rule(lot, ctx):
    from batch_checks import REF_BASE
    findings = []
    for cls, m in ctx.measurements.items():
        ps = [p for p in peers(ctx, cls, 'median_ground_residual')
              if p['ground_n'] >= MIN_N and p['ground_frames'] >= MIN_FRAMES]
        if m['ground_n'] < MIN_N or m['ground_frames'] < MIN_FRAMES or len(ps) < 3:
            continue
        ref = median([p['median_ground_residual'] for p in ps])
        residual = m['median_ground_residual']
        same = m['ground_positive_share'] if residual > 0 else m['ground_negative_share']
        if abs(residual) > .3 and abs(residual-ref) > .25 and same >= .6:
            findings.append(dict(class_name=cls, residual=residual, peer_residual=ref,
                                 n=m['ground_n'], suggested_dz=ref-residual))
    out = result('L-Z', findings, ctx.measurements)
    # Preserve the starter's public summary keys for downstream consumers.
    for cls, m in ctx.measurements.items():
        out['evidence'][f'median_base_{cls.lower()}'] = round(m['median_base'],3)
        out['evidence'][f'n_{cls.lower()}'] = m['n']
    return out


def size_rule(lot, ctx):
    from batch_checks import SIZES
    findings=[]
    for cls,m in ctx.measurements.items():
        ps=peers(ctx,cls)
        if m['n'] < MIN_N or m['frames'] < MIN_FRAMES or len(ps)<3:
            continue
        ref={k:median([p['median_size'][k] for p in ps]) for k in 'lwh'}
        ratios={k:m['median_size'][k]/ref[k] for k in 'lwh'}
        # A conservative second route catches concordant shrink/expansion of a
        # relatively narrow class even when peer medians already carry model bias.
        strong_edges = sum((m['median_size'][k] < lo*.95 or m['median_size'][k] > hi*1.05)
                           and abs(ratios[k]-1)>.10 for k,(lo,hi) in zip('lwh',SIZES[cls]))
        bounded_car = cls == 'Car' and strong_edges >= 2 and m['outside_size_share'] >= .8
        if (any(abs(v-1)>.15 for v in ratios.values()) and m['outside_size_share']>=.5) or bounded_car:
            findings.append(dict(class_name=cls,ratios=ratios,peer_size=ref,n=m['n'],
                                 bounded_car_control=bounded_car,
                                 suggested_scale={k:1/v for k,v in ratios.items()}))
    return result('L-SIZE',findings,ctx.measurements)


def yaw_rule(lot,ctx):
    m=ctx.measurements.get('Cyclist');findings=[]
    ps=[p for p in peers(ctx,'Cyclist','reversed_share') if p['yaw_pair_n']>=MIN_N]
    if m and m['yaw_pair_n']>=MIN_N and m['yaw_pair_frames']>=MIN_FRAMES and len(ps)>=3:
        ref=median([p['reversed_share'] for p in ps])
        if m['reversed_share']>=.6 and m['reversed_share']-ref>=.3:
            findings.append(dict(class_name='Cyclist',n=m['yaw_pair_n'],reversed_share=m['reversed_share'],
                                 peer_share=ref,requires='At least two camera observations before any yaw correction'))
    return result('L-YAW',findings,ctx.measurements)


def xy_rule(lot,ctx):
    findings=[]
    for cls,m in ctx.measurements.items():
        ps=[p for p in peers(ctx,cls) if p['offset_n']>=MIN_N and p['offset_frames']>=MIN_FRAMES]
        if m['offset_n']<MIN_N or m['offset_frames']<MIN_FRAMES or len(ps)<3:
            continue
        dx,dy=m['median_xy_offset']
        ref=[median([p['median_xy_offset'][i] for p in ps]) for i in (0,1)]
        distance=math.hypot(dx-ref[0],dy-ref[1])
        if math.hypot(dx,dy)>.3 and distance>.3 and m['xy_coherence']>=.7:
            findings.append(dict(class_name=cls,offset=[dx,dy],peer_offset=ref,peer_distance=distance,
                                 n=m['offset_n'],suggested_dx=dx-ref[0],suggested_dy=dy-ref[1],
                                 caveat='Visible-surface bias: verify with independent boxes before applying'))
    return result('L-XY',findings,ctx.measurements)
