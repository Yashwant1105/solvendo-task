import unittest

from reconciler.names import normalise_name


class NormaliseName(unittest.TestCase):
    def check(self, raw, core, suffix):
        self.assertEqual(normalise_name(raw), (core, suffix), raw)

    def test_case_punctuation_and_spacing(self):
        for raw in ("Reliance Industries Ltd.", "RELIANCE  INDUSTRIES LIMITED",
                    "reliance inds ltd"):
            self.check(raw, "reliance industries", "ltd")

    def test_dotted_and_long_suffixes(self):
        self.check("Acme S.A.R.L.", "acme", "sarl")
        self.check("Acme G.M.B.H.", "acme", "gmbh")
        self.check("Acme P.L.C.", "acme", "plc")
        self.check("Acme Kabushiki Kaisha", "acme", "kk")
        self.check("Acme Aktiengesellschaft", "acme", "ag")
        self.check("Acme Co., Ltd.", "acme", "coltd")

    def test_compound_suffixes_stay_distinct(self):
        self.check("Acme Pte. Ltd.", "acme", "pteltd")
        self.check("Acme Pvt Ltd", "acme", "pvtltd")
        self.check("Acme Private Limited", "acme", "pvtltd")
        self.check("Acme P Ltd", "acme", "pvtltd")
        self.check("Acme Pet. Ltd.", "acme", "pteltd")
        self.check("Acme FinancePte Ltd", "acme finance", "pteltd")
        self.check("Acme Group Ltd", "acme group", "ltd")

    def test_suffix_typos(self):
        self.check("Acme Liimited", "acme", "ltd")
        self.check("Acme lmiited", "acme", "ltd")
        self.check("Acme Corporration", "acme", "corp")
        self.check("Acme Aktinegesellschaft", "acme", "ag")

    def test_shifted_and_glued_suffixes(self):
        self.check("Acme powerf ze", "acme power", "fze")
        self.check("Acme HoldingsL tda.", "acme holdings", "ltda")
        self.check("Acme Resinsllc", "acme resins", "llc")
        self.check("solzon and co resinsltd.", "solzon and co resins", "ltd")

    def test_short_suffix_letters_inside_a_word_are_kept(self):
        self.check("Mimosa", "mimosa", "")
        self.check("Chicago Zinc", "chicago zinc", "")

    def test_similar_real_words_are_not_repaired(self):
        self.check("Acme United Limited", "acme united", "ltd")

    def test_abbreviations_and_connectors(self):
        self.check("Orvesh Bros. Forgings gmbh", "orvesh brothers forgings", "gmbh")
        self.check("Bharika O/S Rubber PTE LTD", "bharika overseas rubber", "pteltd")
        self.check("Wenwan  & Co Fisheries SA", "wenwan and co fisheries", "sa")

    def test_blank_and_suffix_only(self):
        self.check("", "", "")
        self.check("   ", "", "")
        self.check("Ltd", "", "ltd")


if __name__ == "__main__":
    unittest.main()
