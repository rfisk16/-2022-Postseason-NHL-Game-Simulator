#2022 Simulator; Same process as NHL Season Simulator code
import random
bruinsgf=305/82
bruinsga=177/82
bruinspoints=0
bruins=4
bruins2=2

panthersgf=290/82
panthersga=273/82
pantherspoints=0
panthers=3
panthers2=2

lightninggf=283/82
lightningga=254/82
lightningpoints=0
lightning=4
lightning2=2

mapleleafsgf=279/82
mapleleafsga=222/82
mapleleafspoints=0
mapleleafs=4
mapleleafs2=2

hurricanesgf=266/82
hurricanesga=213/82
hurricanespoints=0
hurricanes=3
hurricanes2=2

rangersgf=277/82
rangersga=219/82
rangerspoints=0
rangers=4
rangers2=2

islandersgf=243/82
islandersga=222/82
islanderspoints=0
islanders=3
islanders2=2

devilsgf=291/82
devilsga=226/82
devilspoints=0
devils=3
devils2=2

avalanchegf=280/82
avalanchega=226/82
avalanchepoints=0
avalanche=4
avalanche2=2

wildgf=246/82
wildga=225/82
wildpoints=0
wild=3
wild2=2

starsgf=285/82
starsga=218/82
starspoints=0
stars=4
stars2=2

krakengf=289/82
krakenga=256/82
krakenpoints=0
kraken=3
kraken2=2

oilersgf=325/82
oilersga=260/82
oilerspoints=0
oilers=4
oilers2=2

kingsgf=280/82
kingsga=257/82
kingspoints=0
kings=3
kings2=2

goldenknightsgf=272/82
goldenknightsga=229/82
goldenknightspoints=0
goldenknights=4
goldenknights2=2

jetsgf=247/82
jetsga=225/82
jetspoints=0
jets=3
jets2=2

tm1points=0
tm2points=0
team1=input("Team one initals")
team2=input("Team two initals")
if team1=="bruins":
  line="Bruins"
  tm1ga=bruinsga
  tm1gf=bruinsgf
  tm1=bruins
  tm12=bruins2
elif team1=="panthers":
  line="Panthers"
  tm1ga=panthersga
  tm1gf=panthersgf
  tm1=panthers
  tm12=panthers2
elif team1=="lightning":
  line="Lightning"
  tm1ga=lightningga
  tm1gf=lightninggf
  tm1=lightning
  tm12=lightning2
elif team1=="mapleleafs":
  line="Maple Leafs"
  tm1ga=mapleleafsga
  tm1gf=mapleleafsgf
  tm1=mapleleafs
  tm12=mapleleafs2
elif team1=="hurricanes":
  line="Hurricanes"
  tm1ga=hurricanesga
  tm1gf=hurricanesgf
  tm1=hurricanes
  tm12=hurricanes2
elif team1=="rangers":
  line="Rangers"
  tm1ga=rangersga
  tm1gf=rangersgf
  tm1=rangers
  tm12=rangers2
elif team1=="islanders":
  line="Islanders"
  tm1ga=islandersga
  tm1gf=islandersgf
  tm1=islanders
  tm12=islanders2
elif team1=="devils":
  line="Devils"
  tm1ga=devilsga
  tm1gf=devilsgf
  tm1=devils
  tm12=devils2
elif team1=="avalanche":
  line="Avalanche"
  tm1ga=avalanchega
  tm1gf=avalanchegf
  tm1=avalanche
  tm12=avalanche2
elif team1=="stars":
  line="Stars"
  tm1ga=starsga
  tm1gf=starsgf
  tm1=stars
  tm12=stars2
elif team1=="wild":
  line="Wild"
  tm1ga=wildga
  tm1gf=wildgf
  tm1=wild
  tm12=wild2
elif team1=="kraken":
  line="Kraken"
  tm1ga=krakenga
  tm1gf=krakengf
  tm1=kraken
  tm12=kraken2
elif team1=="jets":
  line="Jets"
  tm1ga=jetsga
  tm1gf=jetsgf
  tm1=jets
  tm12=jets2
elif team1=="goldenknights":
  line="Golden Knights"
  tm1ga=goldenknightsga
  tm1gf=goldenknightsgf
  tm1=goldenknights
  tm12=goldenknights2
elif team1=="oilers":
  line="Oilers"
  tm1ga=oilersga
  tm1gf=oilersgf
  tm1=oilers
  tm12=oilers2
elif team1=="kings":
  line="Kings"
  tm1ga=kingsga
  tm1gf=kingsgf
  tm1=kings
  tm12=kings2
#Tm2
if team2=="bruins":
  line2="Bruins"
  tm2ga=bruinsga
  tm2gf=bruinsgf
  tm2=bruins
  tm22=bruins2
elif team2=="panthers":
  line2="Panthers"
  tm2ga=panthersga
  tm2gf=panthersgf
  tm2=panthers
  tm22=panthers2
elif team2=="lightning":
  line2="Lightning"
  tm2ga=lightningga
  tm2gf=lightninggf
  tm2=lightning
  tm22=lightning2
elif team2=="mapleleafs":
  line2="Maple Leafs"
  tm2ga=mapleleafsga
  tm2gf=mapleleafsgf
  tm2=mapleleafs
  tm22=mapleleafs2
elif team2=="hurricanes":
  line2="Hurricanes"
  tm2ga=hurricanesga
  tm2gf=hurricanesgf
  tm2=hurricanes
  tm22=hurricanes2
elif team2=="rangers":
  line2="Rangers"
  tm2ga=rangersga
  tm2gf=rangersgf
  tm2=rangers
  tm22=rangers2
elif team2=="islanders":
  line2="Islanders"
  tm2ga=islandersga
  tm2gf=islandersgf
  tm2=islanders
  tm22=islanders2
elif team2=="devils":
  line2="Devils"
  tm2ga=devilsga
  tm2gf=devilsgf
  tm2=devils
  tm22=devils2
elif team2=="avalanche":
  line2="Avalanche"
  tm2ga=avalanchega
  tm2gf=avalanchegf
  tm2=avalanche
  tm22=avalanche2
elif team2=="stars":
  line2="Stars"
  tm2ga=starsga
  tm2gf=starsgf
  tm2=stars
  tm22=stars2
elif team2=="wild":
  line2="Wild"
  tm2ga=wildga
  tm2gf=wildgf
  tm2=wild
  tm22=wild2
elif team2=="kraken":
  line2="Kraken"
  tm2ga=krakenga
  tm2gf=krakengf
  tm2=kraken
  tm22=kraken2
elif team2=="jets":
  line2="Jets"
  tm2ga=jetsga
  tm2gf=jetsgf
  tm2=jets
  tm22=jets2
elif team2=="goldenknights":
  line2="Golden Knights"
  tm2ga=goldenknightsga
  tm2gf=goldenknightsgf
  tm2=goldenknights
  tm22=goldenknights2
elif team2=="oilers":
  line2="Oilers"
  tm2ga=oilersga
  tm2gf=oilersgf
  tm2=oilers
  tm22=oilers2
elif team2=="kings":
  line2="Kings"
  tm2ga=kingsga
  tm2gf=kingsgf
  tm2=kings
  tm22=kings2
#Game Sim
games=1
for i in range(games):
  gf=tm1gf+tm2ga
  gf/=2
  gfaddition1=random.randint(1,3)
  if gfaddition1==1:
    gfsubtraction=random.randint(1,tm12)
    gf-=gfsubtraction
  elif gfaddition1==2:
    gfaddition=random.randint(1,tm1)
    gf+=gfaddition
  else:
    gf+=0
  ga=tm2gf+tm1ga
  ga/=2
  gaaddition1=random.randint(1,3)
  if gaaddition1==1:
    gasubtraction=random.randint(1,tm22)
    ga-=gasubtraction
  elif gaaddition1==2:
    gaaddition=random.randint(1,tm2)
    ga+=gaaddition
  else:
    ga+=0
  if gf>ga:
    tm1points+=2
  elif gf==ga: 
    tie=random.randint(1,2)
    if tie == 1:
      tm1points+=2
    else:
      tm2points+=2
  else:
    tm2points+=2
  if tm1points > tm2points:
    print("The")
    print(line)
    print("won")
    gf=round(gf)
    ga=round(ga)
    print(gf)
    print("to")
    print(ga)
  else:
    print("The")
    print(line2)
    print("won")
    gf=round(gf)
    ga=round(ga)
    print(ga)
    print("to")
    print(gf)
  gf=0
  ga=0