from translate import Translator

tarjima=Translator(to_lang="uz",from_lang="en")

f1=open("translate.txt")
f2=open("tarjima.txt","w")
gap=f1.read()
natija=tarjima.translate(gap)
f2.write(natija)
f2.close()