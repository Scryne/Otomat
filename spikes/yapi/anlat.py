import sys; from pathlib import Path
from otomat.film import anlatim as A
B=["In the spring of 1872, men were digging in a room seventy-eight feet below New York's East River.",
"It had walls. It had a ceiling. It had lamps.","But it did not have a floor.",
"Under their boots was the bare riverbed, and nothing was sealed against the water.","So why didn't the river drown them?"]
m=sys.argv[1]; ses={"ming":"UK_George","chatterbox":"bm_george"}[m]
y,z,k=A.seslendir([(0,b) for b in B],ses,Path("calisma/yapi/ses_"+m).resolve(),motor=m)
print(y,*z,*k,sep="\n")
