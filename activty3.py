class india():
    def captial(self):
        print("new delhi is the captial of india")
    def language(self):
        print(" india has 22 official languages which are:	Hindi,English,Assamese,Bengali,BodoDogri,Gujarati,Kannada,Kashmiri,Konkani,Maithili,Malayalam,Marathi,Meitei,Nepali,Odia,Punjabi,Sanskrit,Santali,Sindhi,Tamil,Telugu,Urdu")
    def type(self):
        print("india is a country in the tropial region,it is an advanced country")
class Maldives():
    def captial(self):
        print("male' is the captial of maldives")
    def language(self):
        print(" maldive has 1 official language:Dhivehi with English as a secondary language")
    def type(self):
        print("maldives is a country in the tropial region,it is a small country")
obj_ind=india()
obj_mv=Maldives()
for country in(obj_ind,obj_mv):
    country.captial()
    country.language()
    country.type()