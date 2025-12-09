class WriteObject(): # abtract
    def __init__(self):
        raise Exception('WriteObject cant be instantiated')
    
    def write(self, text):
        raise Exception('WriteObject cant write, please instantiate a Pencil, Ink Pen or Ball Pen')
    
class Pencil(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        if self.__sharp_enough():
            return text
        else:
            self.__sharpen()
            return text
        
    # private
    def __sharp_enough(self):
        # check if the pencil is sharp enough
        pass

    def __sharpen(self):
        # sharpen the pencil
        pass

class BallPen(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        self.__turn_on()
        return text
    
    #private
    def __turn_on():
        # turn on the ball pen
        pass


class InkPen(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        if self.__has_enough_ink():
            return text
        else:
            self.__refill_ink()
            return text
        
    #private

    def __has_enough_ink(self):
        # check if there is enough ink
        pass

    def __refill_ink(self):
        # refill the ink
        pass


# BallPen, InkPen and Pencil => WriteObject 
class Notebook():
    def __init__(self, write_object):
        self.write_object = write_object

    def write(self, text):
        return self.write_object.write(text) ## ==> Single Responsibility Principle, Liskov Substitution principle