from enum  import Enum

class Person:
    def __init__(self, name):
        self.name = name

class Relationship(Enum):
    PARENT = 1
    CHILD = 2
    SIBLING = 3

class Relationships(RelationshipBrowser):
    def __init__(self):
        self.relations = []

    def add_parent_add_child(self, parent, child):
        self.parent = parent
        self.child = child


class Research:
    def __init__(self, Research):
        self.Research = Research