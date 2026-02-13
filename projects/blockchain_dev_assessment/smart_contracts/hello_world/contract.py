from algopy import ARC4Contract, String, Box
from algopy.arc4 import abimethod


class HelloWorld(ARC4Contract):

    def __init__(self) -> None:
        self.greeting_box = Box(String, key=b"GREETING_BOX")

    @abimethod()
    def hello(self, name: String) -> String:
        greeting = "Hello, " + name
        self.greeting_box.value = greeting
        return greeting

    @abimethod(readonly=True)
    def get_last_greeting(self) -> String:
        return self.greeting_box.value
