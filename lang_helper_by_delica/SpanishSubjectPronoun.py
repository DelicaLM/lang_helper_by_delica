
from lang_constants import *
import error_helper_by_delica as error_lib
import lang_helper_by_delica.SubjectPronoun as SubjectPronoun

class SpanishSubjectPronoun(SubjectPronoun):
    def __init__(self, pronoun, person_num, is_plural=False, is_formal=False, gender=BOTH_GENDERS):
        super().__init__(pronoun, person_num, is_plural, is_formal, gender)
        # if self.subject_pronoun == "on":
        #     self.alt_person_num = 1
        #     self.alt_is_plural = True
        #     self.alt_is_formal = False
        #     self.alt_eng_def = "we"
        # elif self.subject_pronoun == "vous":
        #     self.alt_person_num = 2
        #     self.alt_is_plural = False
        #     self.alt_is_formal = True


