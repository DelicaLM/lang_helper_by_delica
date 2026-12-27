
from lang_constants import *
import error_helper_by_delica as error_lib

class SubjectPronoun:
    def __init__(self, pronoun, person_num, is_plural=False, is_formal=False, gender=BOTH_GENDERS):
        error_lib.check_type(pronoun, str, "subject pronoun", prefix="SubjectPronoun Object Constructor")
        error_lib.check_value_is_in_set(person_num, PERSON_OPTIONS,
                                        "person number (as in first-person, second-person, or third-person",
                                        prefix="SubjectPronoun Object Constructor")
        error_lib.check_type(is_plural, bool, "is plural flag", prefix="SubjectPronoun Object Constructor")
        error_lib.check_type(is_formal, bool, "is formal flag", prefix="SubjectPronoun Object Constructor")
        error_lib.check_value_is_in_set(gender, WORD_GENDERS, "subject pronoun gender",
                                        prefix="SubjectPronoun Object Constructor")
        self.subject_pronoun = pronoun
        self.person_num = person_num
        self.is_plural = is_plural
        self.gender = gender
        self.eng_def = ""
        if person_num == 1 and not is_plural:
            self.eng_def = "I"
        elif person_num == 1 and is_plural:
            self.eng_def = "we"
        elif person_num == 2 and not is_plural:
            self.eng_def = "you"
        elif person_num == 2 and is_plural and is_formal:
            self.eng_def = "you all"
        elif person_num == 2 and is_plural and not is_formal:
            self.eng_def = "you guys"
        elif person_num == 3 and not is_plural:
            if is_formal:
                self.eng_def = "you"
            elif gender == BOTH_GENDERS or NO_GENDER:
                self.eng_def = "one"
            elif gender == MASCULINE:
                self.eng_def = "he"
            elif gender == FEMININE:
                self.eng_def = "she"
        elif person_num == 3 and is_plural:
            if is_formal:
                self.eng_def = "you all"
            else:
                self.eng_def = "they"
        self.alt_person_num = None
        self.alt_is_plural = None
        self.alt_is_formal = None
        self.alt_eng_def = None
        self.conj_label = None

    def __str__(self):
        return self.subject_pronoun


        #self.eng_def = eng_def