#!/usr/bin/python
# -*- coding: utf-8 -*-

from Interface2 import Interface2
from Entity import Entity


class Entity(Interface2, Entity):
    def __init__(self):
        self.name = None
        self.surf = None
        self.rect = None

    def move(self, ):
        pass
