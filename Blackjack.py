import time
import random
provided=2500
money=2500
while True:

  x=0
  y=0
  Clubs=['♧A','♧2','♧3','♧4','♧5','♧6','♧7','♧8','♧9','♧10','♧J10','♧Q10','♧K']
  Diamond=['♢A','♢2','♢3','♢4','♢5','♢6','♢7','♢8','♢9','♢10','♢J10','♢Q10','♢K']
  Hearts=['♡A','♡2','♡3','♡4','♡5','♡6','♡7','♡8','♡9','♡10','♡J10','♡Q10','♡K']
  Spades=['♤A','♤2','♤3','♤4','♤5','♤6','♤7','♤8','♤9','♤10','♤J10','♤Q10','♤K']
  Suits=[Clubs,Diamond,Hearts,Spades]
  Player_Cards=[]
  Computer_Cards=[]
  Removed_Cards=[]

  while True:
    while True:
       bet=int(input('How much do you wish to bet? [ 1 | 2 | 5 | 10 | 50 | 100 | 200 | 500 ]'))
       if money>=bet>0:
        break
       if money<bet:
        print("You don't have that much money.")
       elif bet==0:
        print('You cannot bet 0.')
    while True:
      print('______________________________________________________________________')
      print()
      perm=(input('Do you wish to Hit or Pass?:'))
      perm=perm.lower()

      if perm=='hit':                                   #User Hits

        suit_type=random.randint(0,3)
        suit=Suits[suit_type]
        Card=random.choice(suit)
        Removed_Cards.append(Card)
        suit.remove(Card)
        Player_Cards.append(Card)
        a=''
        for q in Card:
          if q.isnumeric()==True:
            a+=q
        a=int(a)

        if a==1:
          ask=int(input('What do you want your ace to be?[1 or 11]:'))      #ace exception
          if ask==1:
            a=1
          elif ask==11:
            a=11

        x+=a        #Adding for user

        print('Player: ',Card,' --> ',x)
        print('Dealer: ',y)

      if x>21:
        print('Busted')
        print()
        print('You lost',bet)         #Busted user
        money=money-bet
        break

      if perm=='pass':                       #User pass
        print('______________________________________________________________________')
        print()
        l=input('')
        while True:
          time.sleep(2)

          suit_type=random.randint(0,3)
          suit=Suits[suit_type]
          Card=random.choice(suit)
          Removed_Cards.append(Card)
          suit.remove(Card)
          Computer_Cards.append(Card)
          d=''
          for h in Card:
            if h.isnumeric()==True:
              d+=h
          d=int(d)                  #Loop Computer

          y+=d
          print('Dealer: ',Card,' --> ',y)
          if 21>=y>x:                               #When Dealer win
            break
          if y>=17 and x<=17:                       #When Dealer stop
            break
          if y>21:                                  #When Dealer bust
            break
        print('______________________________________________________________________')
        print()
        print('Player: ',Player_Cards,' --> ',x)
        print('Dealer: ',Computer_Cards,' --> ',y)
        print()
        if y>21:                                  #When Dealer bust
          break
        if 21>y>x:                                #When Dealer win
          break
        if y==21:                                 #When Dealer 21
          break
    if y>21:                                      #Dealer Bust
      print('Dealer lost')
      print()
      print('You earned',bet)
      print('______________________________________________________________________')
      money=money+bet
      break
    if y==x>17:                                   #Both Same
      print('No loss, No gain')
      break
    if 21>=y>x:                                   #Dealer win
      print('Dealer won')
      print()
      print('You lost',bet)
      print('______________________________________________________________________')
      money=money-bet
    break
  print()
  print('You currently have',money)
  print('______________________________________________________________________')
  print()
  if money==0:
    print('You are broke.')
    break
  again=input('Do you wish to play again[ Y:Yes | N:No ]:')
  if again=='N':
    if provided>money:
      print('You lost',provided-money)
    elif provided<money:
      print('You Gained',money-provided)
    elif provided==money:
      print('You neither lost nor gained anything.')
    break
