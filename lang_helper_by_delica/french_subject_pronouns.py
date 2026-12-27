
from lang_helper_by_delica.FrenchSubjectPronoun import FrenchSubjectPronoun
from lang_helper_by_delica.lang_constants import *

JE = FrenchSubjectPronoun("je", FIRST_PERSON, False, False, BOTH_GENDERS)
TU = FrenchSubjectPronoun("tu", SECOND_PERSON, False, False, BOTH_GENDERS)
IL = FrenchSubjectPronoun("il", THIRD_PERSON, False, False, MASCULINE)
ELLE = FrenchSubjectPronoun("elle", THIRD_PERSON, False, False, FEMININE)
ON = FrenchSubjectPronoun("on", THIRD_PERSON, False, False, BOTH_GENDERS)
NOUS = FrenchSubjectPronoun("nous", FIRST_PERSON, True, False, BOTH_GENDERS)
VOUS = FrenchSubjectPronoun("vous", SECOND_PERSON, True, True, BOTH_GENDERS)
ILS = FrenchSubjectPronoun("ils", THIRD_PERSON, True, False, MASCULINE)
ELLES = FrenchSubjectPronoun("elles", THIRD_PERSON, True, False, FEMININE)