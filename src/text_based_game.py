"
"""Project Two starter for the student's text-based adventure game."""

# TODO: Add the full-name comment required by Project Two directions.
# Zeris Hicks


def show_instructions():
    """Display the game objective and available commands."""
    # TODO: Print instructions that match your game and commands.
    print("Sugar Rush: The Battle for Candy Kingdom")
    print("Collect all 6 enchanted items before facing Queen Sugar!")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get <item name>")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    # TODO: Show the current room.
    print("---------------------------")
    print("You are in the", current_room)

    # TODO: Show the current inventory.
    print("Inventory:", inventory)

    # TODO: Show the current-room item when one is available.
    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])

    print("---------------------------")


def main():
    """Run the main gameplay loop."""
    # TODO: Create the full room/item dictionary from your Project One map.
    rooms = {
        "Candy Plaza": {
            "north": "Cupcake Bakery",
            "south": "Peppermint Palace",
            "east": "Chocolate River",
            "west": "Lollipop Forest"
        },
        "Cupcake Bakery": {
            "south": "Candy Plaza",
            "item": "Enchanted Cupcake"
        },
        "Lollipop Forest": {
            "east": "Candy Plaza",
            "south": "Bubblegum Boutique",
            "item": "Lollipop Necklace"
        },
        "Chocolate River": {
            "west": "Candy Plaza",
            "south": "Gummy Garden",
            "item": "Chocolate Key"
        },
        "Bubblegum Boutique": {
            "north": "Lollipop Forest",
            "item": "Bubblegum Bracelet"
        },
        "Peppermint Palace": {
            "north": "Candy Plaza",
            "item": "Peppermint Wand"
        },
        "Gummy Garden": {
            "north": "Chocolate River",
            "south": "Queen's Throne Room",
            "item": "Gummy Crown"
        },
        "Queen's Throne Room": {
            "north": "Gummy Garden"
        }
    }

    # TODO: Set the player's starting room.
    current_room = "Candy Plaza"

    # TODO: Create the player's inventory.
    inventory = []
    required_items = 6

    # TODO: Call the instruction function at the appropriate time.
    show_instructions()

    # TODO: Create the gameplay loop.
    # Within the loop:
    #   - Show player status.
    #   - Prompt for the player's next command.
    #   - Handle valid movement commands.
    #   - Handle valid get-item commands.
    #   - Validate invalid commands.
    #   - Update room/inventory state when appropriate.
    #   - Detect and display the required winning outcome.
    #   - Detect and display the required losing outcome.
    #   - End the loop when the player has won or lost.

    while True:
        show_status(current_room, inventory, rooms)

        # Check whether the player has encountered Queen Sugar.
        if current_room == "Queen's Throne Room":
            if len(inventory) == required_items:
                print("Congratulations! You defeated Queen Sugar!")
                print("Candy Kingdom has been saved!")
            else:
                print("Queen Sugar has defeated you!")
                print("Game over!")

            break

        # Prompt the player for their next command.
        command = input("Enter your move: ").strip().lower()

        # Handle movement commands.
        if command.startswith("go "):
            direction = command[3:].strip()

            if direction in ("north", "south", "east", "west"):
                if direction in rooms[current_room]:
                    current_room = rooms[current_room][direction]
                else:
                    print("You cannot go that way!")
            else:
                print("Invalid direction. Please try again.")

        # Handle item collection commands.
        elif command.startswith("get "):
            requested_item = command[4:].strip()
            room_item = rooms[current_room].get("item")

            if requested_item in [item.lower() for item in inventory]:
                print("You have already collected this item!")

            elif room_item and requested_item == room_item.lower():
                inventory.append(room_item)
                del rooms[current_room]["item"]
                print("You collected the", room_item)

            else:
                print("This item is not available in this room.")

        # Handle invalid commands.
        else:
            print("Invalid command. Please try again.")

    # Display a closing message.
    print("Thanks for playing the game. Hope you had fun!")


if __name__ == "__main__":
    main()

