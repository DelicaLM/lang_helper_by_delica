
from lang_helper_by_delica.FrenchSubjectPronoun import FrenchSubjectPronoun
from lang_helper_by_delica.lang_constants import *
import error_helper_by_delica as error_lib

JE = FrenchSubjectPronoun("je", FIRST_PERSON, False, False, BOTH_GENDERS)
TU = FrenchSubjectPronoun("tu", SECOND_PERSON, False, False, BOTH_GENDERS)
IL = FrenchSubjectPronoun("il", THIRD_PERSON, False, False, MASCULINE)
ELLE = FrenchSubjectPronoun("elle", THIRD_PERSON, False, False, FEMININE)
ON = FrenchSubjectPronoun("on", THIRD_PERSON, False, False, BOTH_GENDERS)
NOUS = FrenchSubjectPronoun("nous", FIRST_PERSON, True, False, BOTH_GENDERS)
VOUS = FrenchSubjectPronoun("vous", SECOND_PERSON, True, True, BOTH_GENDERS)
ILS = FrenchSubjectPronoun("ils", THIRD_PERSON, True, False, MASCULINE)
ELLES = FrenchSubjectPronoun("elles", THIRD_PERSON, True, False, FEMININE)

def choose_fr_subj_pron(person_num, is_plural, is_formal, gender):
    error_lib.check_value_is_in_set(person_num, PERSON_OPTIONS, "person number (as in first-person, " +
                                    "second-person, and third-person)", "choose french subject pronoun function")
    error_lib.check_type(is_plural, bool, "is plural flag", prefix="choose french subject pronoun function")
    error_lib.check_type(is_formal, bool, "is formal flag", prefix="choose french subject pronoun function")
    error_lib.check_value_is_in_set(gender, WORD_GENDERS, "pronoun gender", "choose french subject pronoun function")
    result_pronoun = JE
    if person_num == FIRST_PERSON and is_plural:
        result_pronoun = NOUS
    elif person_num == SECOND_PERSON:
        if not is_plural:
            result_pronoun = TU
        else:
            result_pronoun = VOUS
    elif person_num == THIRD_PERSON:
        if gender == FEMININE:
            if not is_plural:
                result_pronoun = ELLE
            else:
                result_pronoun = ELLES
        else:
            if not is_plural:
                result_pronoun = IL
            else:
                result_pronoun = ILS
    return result_pronoun
