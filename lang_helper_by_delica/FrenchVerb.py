

from lang_helper_by_delica.Verb import Verb
from lang_helper_by_delica.FrenchSubjectPronoun import FrenchSubjectPronoun
from lang_constants import *

import error_helper_by_delica as error_lib

class FrenchVerb(Verb):
    def __init__(self, verb : str, english_def : str = "", verb_type : str = BASIC_VERB_TYPE,
                 first_per_sing : str = None, second_per_sing : str = None, third_per_sing: str = None,
                 first_per_plur: str = None, second_per_plur : str = None, third_per_plur: str = None):
        super().__init__(verb, english_def=english_def, verb_type=verb_type, first_per_sing=first_per_sing,
                         second_per_sing=second_per_sing, third_per_sing=third_per_sing, first_per_plur=first_per_plur,
                         second_per_plur=second_per_plur, third_per_plur=third_per_plur)
        self.eng = english_def

    def print_conjugations(self):
        print(self.verb, f"({self.eng})")
        print("Je", " "*7, self.first_per_sing)
        print("Tu", " "*7, self.second_per_sing)
        print("Il/Elle/On", self.third_per_sing)
        print("Nous", " "*5, self.first_per_plur)
        print("Vous", " "*5, self.second_per_plur)
        print("Ils/Elles ", self.third_per_plur)
        print("")

    def conjugate_for_pronoun(self, french_subject_pronoun : FrenchSubjectPronoun) -> str:
        result = self.verb
        conj_label = french_subject_pronoun.conj_label
        error_lib.check_value_is_in_set(conj_label, FRENCH_CONJUGATION_PATTERNS,
                                        "french subject pronoun conjugation label",
                                        prefix="French verb conjugate for subject pronoun function")
        if conj_label == FRENCH_I_CONJ_LABEL:
            result = self.first_per_sing
        elif conj_label == FRENCH_YOU_CONJ_LABEL:
            result = self.second_per_sing
        elif conj_label == FRENCH_HE_CONJ_LABEL:
            result = self.third_per_sing
        elif conj_label == FRENCH_WE_CONJ_LABEL:
            result = self.first_per_plur
        elif conj_label == FRENCH_YOU_ALL_CONJ_LABEL:
            result = self.second_per_plur
        else:
            result = self.third_per_plur
        return result