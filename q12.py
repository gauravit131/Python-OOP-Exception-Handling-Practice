from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Bike(Vehicle):
    def start(self):
        print("Bike starts")

class Car(Vehicle):
    def start(self):
        print("Car starts")

b = Bike()
b.start()