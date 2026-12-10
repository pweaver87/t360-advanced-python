from BaseProduct import BaseProduct

#a baseproductból importálja be a közös dolgokat, név leírás, ár itt csak az egyedi cuccok maradnak, onnan származtatunk le minden nevet és metódust

class Product(BaseProduct):
    def __init__(self, name, description, price, quantity, location):
        super().__init__(name, description, price)
        self.quantity = quantity
        self.location = location