questions = [
    ["Who is Shah Rukh Khan?", "WWE Wrestler", "Astronaut", "Actor", "Plumber", 3],
    ["What is the capital of France?", "Rome", "Paris", "London", "Berlin", 2],
    ["Which Plane is known as the Red Planet?","Earth", "VEnus", "Mars", "Jupiter", 3],
    ["What is the largest Mammal?", "Elephant", "Blue Whale", "Girrafe", "Shark", 2],
    ["Who wrote 'Romeo and Juliet'?", "William Shakespeare", "kajal", "Jane Austen ", "Homer", 1],
    ["What is the Square root of 64?", "8", "6", "10", "12", 2],
    ["Which country is known as the land of the Rising Sun?", "China", "south korea", "japan", "India", 3],
    ["Who painted the Mona Lisa?", "Vincet van Gogh", "Pablo Picasso", "Leonardo da vinci", "Claude Monet", 3],
    ["What is the fastest land animal", "cat", "Lion", "Cheetah", "Horse", 2],
    ["Which Ocean is the largest?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 2],
    ["What is the Smallest country in the world?", "Vatican city", "Monaco", "San Marino", "Liechtenstein", 2]
    ]

prizes = [100000, 320000, 400000, 500000, 1000000, 2000000, 3000000, 4000000, 5000000, 6000000]

i = 0

for question in questions:
       
       print(question[0])
       print(f"a. {question[1]}")
       print(f"b. {question[2]}")
       print(f"c. {question[3]}")
       print(f"d. {question[4]}")
       
       #check whether the answer is correct or not
       a = int(input("Enter Your  Answer. 1 for a, 2 for b, 3 for c, 4 for d\n"))
       if(question[5] == a):
           print("Correct Answer")
       else:
           print(f"Incorrect, the correct anser was {question[5]}")
           print("Better luck next time")
           break
       
       
       print(f"You won {prizes[i]}")
       i +=1