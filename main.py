# seatwork 1
from pyscript import display, document


fullname='Clarence Dominic Mari'  # string 
ag3_s= 16   # integer 

h3ight= '167cm' #string

countries= ['Japan', 'China', 'Russia'] # list

student_type= False # Boolean → True if new student, False if not 

Dict= {'color':'Blue', 'car_brand':'Ford Raptor','shoe_size':'size 10-11 USA', 'best_friend': 'Papa Jesus'} # dictionary

Fruit =set(['Banana','Apple','Mango', 'Orange','and lemon']) # set

Week = ('monday', 'tuesday', 'wednessday', 'thursday', 'friday', 'saturday', 'sunday') # tuple


display(f'Hello! my name is {fullname}. I am {ag3_s} years old. I am {h3ight} tall. I want to visit the countries of {countries}. Also I am not a new student so it is {student_type} that I am a new student. And here are some more facts about me {Dict}. And some of my favorite fruits are {Fruit}. Here we have the 7 days of the week {Week}.', target= 'result')

document.getElementById('result').innerHTML=f'Hello! my name is <i>{fullname}</i>. I am {ag3_s} years old. I am {h3ight} tall. I want to visit the countries of {countries}. Also I am not a new student so it is {student_type} that I am a new student. And here are some more facts about me {Dict}. And some of my favorite fruits are {Fruit}. Here we have the 7 days of the week {Week}.' 
