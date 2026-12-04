current_location = "1" 
environment = {
    "1": "dirty",
    "2": "dirty"
}




for i in range(4):
    
    room_status = environment[current_location]
    print(f"vacuum is in room {current_location} ({room_status})")
    
    
    if room_status == "dirty":
        environment[current_location] = "clean"  
        print(f"room {current_location} is clean")
    else:
       
        if current_location == "1":
            current_location = "2"
            print("move right to room 2")
        else:
            current_location = "1"
            print("move left to room 1")