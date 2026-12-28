
from lang_helper_by_delica.SpanishSubjectPronoun import SpanishSubjectPronoun
from lang_helper_by_delica.lang_constants import *
import error_helper_by_delica as error_lib

YO = SpanishSubjectPronoun("yo", FIRST_PERSON, False, False, BOTH_GENDERS)
SPAN_TU_PRONOUN = SpanishSubjectPronoun("tù", SECOND_PERSON, False, False, BOTH_GENDERS)
USTED = SpanishSubjectPronoun("usted", SECOND_PERSON, False, True, BOTH_GENDERS)
SPAN_EL_PRONOUN = SpanishSubjectPronoun("èl", THIRD_PERSON, False, False, MASCULINE)
ELLA = SpanishSubjectPronoun("ella", THIRD_PERSON, False, False, FEMININE)
NOSOTROS = SpanishSubjectPronoun("nosotros", FIRST_PERSON, True, False, MASCULINE)
NOSOTRAS = SpanishSubjectPronoun("nosotras", FIRST_PERSON, True, False, FEMININE)
VOSOTROS = SpanishSubjectPronoun("vosotros", SECOND_PERSON, True, False, MASCULINE)
VOSOTRAS = SpanishSubjectPronoun("vosotras", SECOND_PERSON, True, False, FEMININE)
USTEDES = SpanishSubjectPronoun("ustedes", SECOND_PERSON, True, True, BOTH_GENDERS)
ELLOS = SpanishSubjectPronoun("ellas", THIRD_PERSON, True, False, MASCULINE)
ELLAS = SpanishSubjectPronoun("ellas", THIRD_PERSON, True, False, FEMININE)

def choose_sp_subj_pron(person_num, is_plural, is_formal, gender):
    error_lib.check_value_is_in_set(person_num, PERSON_OPTIONS, "person number (as in first-person, " +
                                    "second-person, and third-person)", "choose french subject pronoun function")
    error_lib.check_type(is_plural, bool, "is plural flag", prefix="choose french subject pronoun function")
    error_lib.check_type(is_formal, bool, "is formal flag", prefix="choose french subject pronoun function")
    error_lib.check_value_is_in_set(gender, WORD_GENDERS, "pronoun gender", "choose french subject pronoun function")
    result_pronoun = YO
    if person_num == FIRST_PERSON and is_plural:
        if gender == MASCULINE or BOTH_GENDERS:
            result_pronoun = NOSOTROS
        if gender == FEMININE:
            result_pronoun = NOSOTRAS
    elif person_num == SECOND_PERSON:
        if not is_plural:
            if not is_formal:
                result_pronoun = SPAN_TU_PRONOUN
            else:
                result_pronoun = USTED
        else:
            if is_formal:
                result_pronoun = USTEDES
            elif gender == MASCULINE:
                result_pronoun = VOSOTROS
            else:
                result_pronoun = VOSOTRAS
    elif person_num == THIRD_PERSON:
        if gender == FEMININE:
            if not is_plural:
                result_pronoun = ELLA
            else:
                result_pronoun = ELLAS
        else:
            if not is_plural:
                result_pronoun = SPAN_EL_PRONOUN
            else:
                result_pronoun = ELLOS
    return result_pronoun