from lang_helper_by_delica.Word import Word
from lang_constants import *
from lang_helper_by_delica.SubjectPronoun import SubjectPronoun
import error_helper_by_delica as error_lib

class Verb(Word):
    def __init__(self, verb : str, english_def : str = "", verb_type : str = BASIC_VERB_TYPE,
                 first_per_sing : str = None, second_per_sing : str = None, third_per_sing : str = None,
                 first_per_plur : str = None, second_per_plur : str = None, third_per_plur : str = None,):
        super().__init__(verb, english_def)
        self.verb = verb
        self.verb_type = verb_type
        self.first_per_sing = first_per_sing
        self.second_per_sing = second_per_sing
        self.third_per_sing = third_per_sing
        self.first_per_plur = first_per_plur
        self.second_per_plur = second_per_plur
        self.third_per_plur = third_per_plur

    def get_verb(self):
        return self.verb

    def __str__(self):
        return self.verb

    def conjugate(self, person : str = FIRST_PERSON, is_plural : bool =False):
        result = self.verb
        if not is_plural:
            if person == FIRST_PERSON:
                result = self.first_per_sing
            elif person == SECOND_PERSON:
                result = self.second_per_sing
            else:
                result = self.third_per_sing
        else:
            if person == FIRST_PERSON:
                result = self.first_per_plur
            elif person == SECOND_PERSON:
                result = self.second_per_plur
            else:
                result = self.third_per_plur
        return result

    def conjugate_for_pronoun(self, subject_pronoun : SubjectPronoun):
        error_lib.check_type(subject_pronoun, SubjectPronoun, "subject pronoun",
                             prefix="Conjugate " + self.verb + " for subject pronoun function")
        result = self.conjugate(subject_pronoun.person_num, subject_pronoun.is_plural)
        return result



