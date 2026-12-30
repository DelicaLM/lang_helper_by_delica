
from lang_constants import *
import error_helper_by_delica as error_lib
import lang_helper_by_delica.SubjectPronoun as SubjectPronoun

class FrenchSubjectPronoun(SubjectPronoun):
    def __init__(self, pronoun: str, person_num, is_plural=False, is_formal=False, gender=BOTH_GENDERS):
        super().__init__(pronoun, person_num, is_plural, is_formal, gender)
        if self.subject_pronoun == "je":
            self.conj_label = FRENCH_I_CONJ_LABEL
        elif self.subject_pronoun == "tu":
            self.conj_label = FRENCH_YOU_CONJ_LABEL
        elif self.subject_pronoun == "il":
            self.conj_label = FRENCH_HE_CONJ_LABEL
        elif self.subject_pronoun == "elle":
            self.conj_label = FRENCH_HE_CONJ_LABEL
        elif self.subject_pronoun == "on":
            self.alt_person_num = 1
            self.alt_is_plural = True
            self.alt_is_formal = False
            self.alt_eng_def = "we"
            self.conj_label = FRENCH_HE_CONJ_LABEL
        elif self.subject_pronoun == "nous":
            self.conj_label = FRENCH_WE_CONJ_LABEL
        elif self.subject_pronoun == "vous":
            self.alt_person_num = 2
            self.alt_is_plural = False
            self.alt_is_formal = True
            self.alt_eng_def = "you"
            self.conj_label = FRENCH_YOU_ALL_CONJ_LABEL
        elif self.subject_pronoun == "ils" or self.subject_pronoun == "elles":
            self.conj_label = FRENCH_THEY_CONJ_LABEL



