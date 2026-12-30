
from lang_helper_by_delica.lang_constants import *
from lang_helper_by_delica.french_subject_pronouns import *
from lang_helper_by_delica.FrenchVerb import FrenchVerb
from lang_helper_by_delica.FrenchSubjectPronoun import FrenchSubjectPronoun
from lang_helper_by_delica.SentenceBuilder import SentenceBuilder

import error_helper_by_delica as error_lib

class FrenchSentenceBuilder:
    def __init__(self):
        self.lang = "french"

        pass

    def build_subject_verb_clause(self, subj_pron : FrenchSubjectPronoun, verb : FrenchVerb):
        error_lib.check_type(subj_pron, FrenchSubjectPronoun, "french subject pronoun",
                             prefix="build subject verb clause function in FrenchSentenceBuilder")
        result_clause = subj_pron.subject_pronoun.capitalize()
        conj_verb = verb.conjugate(subj_pron)
        result_clause += " " + conj_verb
        return result_clause





