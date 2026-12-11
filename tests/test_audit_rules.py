import copy
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import batch_metrics as bm
from labkit.git_gate import team_members, check_member_reports, FINAL_ADDITIONS


def metrics():
    return dict(n=20, frames=4, median_size=dict(l=4.4,w=1.8,h=1.5),outside_size_share=0,
                median_base=-1.7,ground_n=20,ground_frames=4,median_ground_residual=0,
                ground_positive_share=0,ground_negative_share=0,offset_n=20,offset_frames=4,
                median_xy_offset=[0,0],xy_coherence=0,yaw_pair_n=20,yaw_pair_frames=4,reversed_share=.1)


class AuditRuleTest(unittest.TestCase):
    def context(self, **changes):
        target=metrics();target.update(changes)
        return SimpleNamespace(lot_name='lo1',measurements={'Car':target,'Cyclist':target},
            peer_measurements={f'lo{i}':{'Car':metrics(),'Cyclist':metrics()} for i in range(2,7)})

    def test_clean_controls_and_model_wide_bias_do_not_flag(self):
        ctx=self.context()
        for fn in (bm.base_rule,bm.size_rule,bm.xy_rule,bm.yaw_rule):
            self.assertFalse(fn([],ctx)['flag'])
        ctx=self.context(median_ground_residual=.5,ground_positive_share=.9)
        for group in ctx.peer_measurements.values():
            for m in group.values():m.update(median_ground_residual=.5,ground_positive_share=.9)
        self.assertFalse(bm.base_rule([],ctx)['flag'])

    def test_isolated_vertical_shift_and_size_bias(self):
        ctx=self.context(median_ground_residual=.6,ground_positive_share=.9)
        self.assertEqual(bm.base_rule([],ctx)['type'],'L-Z')
        ctx=self.context(median_size=dict(l=5.72,w=2.34,h=1.95),outside_size_share=.8)
        self.assertEqual(bm.size_rule([],ctx)['type'],'L-SIZE')
        ctx.measurements['Car']['n']=2;ctx.measurements['Cyclist']['n']=2
        self.assertFalse(bm.size_rule([],ctx)['flag'])

    def test_heading_requires_support_and_is_not_a_correction(self):
        ctx=self.context(reversed_share=.85)
        out=bm.yaw_rule([],ctx)
        self.assertEqual(out['type'],'L-YAW')
        self.assertIn('camera',out['evidence']['candidates'][0]['requires'])
        ctx.measurements['Cyclist']['yaw_pair_n']=2
        self.assertFalse(bm.yaw_rule([],ctx)['flag'])

    def test_car_table_violation_needs_two_edges_and_high_prevalence(self):
        ctx=self.context(median_size=dict(l=3.5,w=1.48,h=1.3),outside_size_share=.9)
        self.assertEqual(bm.size_rule([],ctx)['type'],'L-SIZE')
        ctx=self.context(median_size=dict(l=4.4,w=1.6,h=1.5),outside_size_share=.9)
        self.assertFalse(bm.size_rule([],ctx)['flag'])

    def test_xy_requires_coherence_and_independent_frames(self):
        ctx=self.context(median_xy_offset=[.6,.2],xy_coherence=.9)
        self.assertEqual(bm.xy_rule([],ctx)['type'],'L-XY')
        for m in ctx.measurements.values():m['xy_coherence']=.3
        self.assertFalse(bm.xy_rule([],ctx)['flag'])
        for m in ctx.measurements.values():m.update(xy_coherence=.9,offset_frames=1)
        self.assertFalse(bm.xy_rule([],ctx)['flag'])

    def test_real_alphanumeric_mssv_supported_without_relaxing_report_roster(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'TEAM.md').write_text('## Thành viên\n| MSSV | Họ và tên | Mã vai | Phần việc |\n| --- | --- | --- | --- |\n| 2A202603231 | Thành | P1 | Script |\n## Chia vòng\n',encoding='utf-8')
            self.assertEqual(team_members(root),{'2A202603231'})
            f=root/'report/team/2A202603231_DinhTuanThanh.md';f.parent.mkdir(parents=True);f.write_text('Evidence pending',encoding='utf-8')
            check_member_reports(root,{'report/team/2A202603231_DinhTuanThanh.md'})
            self.assertTrue(FINAL_ADDITIONS.fullmatch('report/team/2A202603231_DinhTuanThanh.md'))
            with self.assertRaises(ValueError):check_member_reports(root,set())
