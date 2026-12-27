
from lang_helper_by_delica.SpanishSubjectPronoun import SpanishSubjectPronoun
from lang_helper_by_delica.lang_constants import *

YO = SpanishSubjectPronoun("yo", FIRST_PERSON, False, False, BOTH_GENDERS)
SPAN_TU = SpanishSubjectPronoun("tù", SECOND_PERSON, False, False, BOTH_GENDERS)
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
