"""Default competition configs are 40 Hz; 50 Hz is explicitly selected."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ConfigRateTests(unittest.TestCase):
    def test_default_and_explicit_rates(self):
        for size in [1, 3, 5, 6, 8]:
            for suffix, rate in [('', 40), ('_svfps50', 50)]:
                with self.subTest(size=size, rate=rate):
                    text=(ROOT/'configs'/f'legacy{size}{suffix}.config').read_text()
                    self.assertEqual(re.findall(r'^\s*setl\s+sv_fps\s+"(\d+)"',text,re.M),[str(rate)])
                    self.assertIn('luascripts/pappaliiga/pappahighlights.lua',text)
                    self.assertIn('luascripts/stats.lua',text)

    def test_obsolete_40_aliases_removed(self):
        for size in [1,3,5,6,8]:
            self.assertFalse((ROOT/'configs'/f'legacy{size}_svfps40.config').exists())

    def test_recovered_8on8_rules_and_integration(self):
        for suffix, rate in [('', 40), ('_svfps50', 50)]:
            text = (ROOT/'configs'/f'legacy8{suffix}.config').read_text()
            for name, value in [('team_maxSoldiers', '2'),
                                ('team_maxMortars', '1'),
                                ('team_maxLandmines', '6')]:
                self.assertEqual(re.findall(rf'^\s*setl\s+{name}\s+"([^"]+)"', text, re.M)[0], value)
            self.assertIn(f'sv_cvar snaps EQ {rate}', text)
            self.assertIn('set g_log "legacy8.log"', text)
            modules = re.search(r'setl lua_modules "([^"]+)"', text)[1].split(';')
            reference = (ROOT/'configs'/'legacy6.config').read_text()
            self.assertEqual(modules, re.search(r'setl lua_modules "([^"]+)"', reference)[1].split(';'))
            for module in modules:
                self.assertTrue((ROOT/module).is_file(), module)

if __name__=='__main__':
    unittest.main()
