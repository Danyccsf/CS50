import sqlite3  

# List of all cultures
cultures = [    
  "Chavin",
  "Paracas",
  "Nazca",
  "Mochica",
  "Chimu",
  "Tiahuanaco",
  "Wari"
]

# Sort the list
cultures = sorted(cultures)  

# Connect to the database
connection = sqlite3.connect("cultures.db") 

# Create a cursor object
cursor = connection.cursor()

# Create the table
cursor.execute("create table cultures (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)")

# Loop through the list of cultures
for i in range(len(cultures)): 
  
  # Insert the data into the table
  cursor.execute("insert into cultures (name) values (?)",[cultures[i]]) 
  
  # Print the data added
  print("added ", cultures[i])  

# Save the changes
connection.commit() 

# Close the connection
connection.close() 