import os
import random

# Constants
MAX_PLAYERS_PER_SCHOOL = 2

# File paths
REGISTERED_FILE = 'Registered_list.txt'
PREVIOUS_RESULTS_FILE = 'Previous_result.txt'

def load_seeds():
    """Load seed players from Previous_result.txt"""
    seeds = set()
    if os.path.exists(PREVIOUS_RESULTS_FILE):
        with open(PREVIOUS_RESULTS_FILE, 'r') as f:
            for line in f:
                name = line.strip()
                if name:
                    seeds.add(name)
    return seeds

def load_registered():
    """Load registered players from Registered_list.txt"""
    players = []
    if os.path.exists(REGISTERED_FILE):
        with open(REGISTERED_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    player = {
                        'name': parts[0],
                        'school': parts[1],
                        'hkid': parts[2],
                        'seed': parts[3] == 'True'
                    }
                    players.append(player)
    return players

def save_registered(players):
    """Save registered players to Registered_list.txt"""
    with open(REGISTERED_FILE, 'w') as f:
        for player in players:
            seed_str = 'True' if player['seed'] else 'False'
            f.write(player['name'] + ',' + player['school'] + ',' + player['hkid'] + ',' + seed_str + '\n')

def count_players_per_school(players):
    """Count players per school"""
    counts = {}
    for player in players:
        school = player['school']
        if school in counts:
            counts[school] = counts[school] + 1
        else:
            counts[school] = 1
    return counts

def register_player(seeds, players):
    """Register a new player"""
    name = input("Enter player name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return False

    school = input("Enter school name: ").strip()
    if not school:
        print("School cannot be empty.")
        return False

    hkid = input("Enter HKID: ").strip()
    if not hkid:
        print("HKID cannot be empty.")
        return False

    # Check if school already has max players
    counts = count_players_per_school(players)
    if school in counts and counts[school] >= MAX_PLAYERS_PER_SCHOOL:
        print("School " + school + " already has " + str(MAX_PLAYERS_PER_SCHOOL) + " players registered.")
        return False

    # Check if already registered
    for p in players:
        if p['hkid'] == hkid:
            print("Player with this HKID already registered.")
            return False

    # Check if seed
    is_seed = False
    for s in seeds:
        if s == name:
            is_seed = True
            break

    player = {
        'name': name,
        'school': school,
        'hkid': hkid,
        'seed': is_seed
    }

    players.append(player)
    save_registered(players)
    print("Player " + name + " registered successfully.")
    return True

def next_power_of_two(n):
    if n <= 0:
        return 1
    power = 1
    while power < n:
        power = power * 2
    return power

def allocate_matches(players):
    """Allocate first round matches"""
    if not players:
        print("No players registered.")
        return

    total_players = len(players)
    next_power = next_power_of_two(total_players)
    byes = next_power - total_players

    print("Total players: " + str(total_players))
    print("Next power of 2: " + str(next_power))
    print("Byes: " + str(byes))

    # Separate seeds and non-seeds
    seeds = []
    non_seeds = []
    for p in players:
        if p['seed']:
            seeds.append(p)
        else:
            non_seeds.append(p)

    # Shuffle non-seeds
    random.shuffle(non_seeds)

    # Arrange: alternate seeds and non-seeds
    arranged = []
    seed_idx = 0
    non_seed_idx = 0
    for i in range(next_power):
        if i % 2 == 0 and seed_idx < len(seeds):
            arranged.append(seeds[seed_idx])
            seed_idx = seed_idx + 1
        elif non_seed_idx < len(non_seeds):
            arranged.append(non_seeds[non_seed_idx])
            non_seed_idx = non_seed_idx + 1
        else:
            arranged.append(None)  # Bye

    # Now, pair them
    matches = []
    for i in range(0, len(arranged), 2):
        p1 = arranged[i]
        p2 = arranged[i+1] if i+1 < len(arranged) else None
        if p1 is None and p2 is None:
            continue
        matches.append((p1, p2))

    print("\nFirst Round Matches:")
    for i in range(len(matches)):
        p1, p2 = matches[i]
        match_num = i + 1
        if p1 is None:
            print("Match " + str(match_num) + ": Bye vs " + p2['name'] + " (" + p2['school'] + ")")
        elif p2 is None:
            print("Match " + str(match_num) + ": " + p1['name'] + " (" + p1['school'] + ") vs Bye")
        else:
            print("Match " + str(match_num) + ": " + p1['name'] + " (" + p1['school'] + ") vs " + p2['name'] + " (" + p2['school'] + ")")

def main():
    seeds = load_seeds()
    players = load_registered()

    while True:
        print("\n1. Register Player")
        print("2. View Registered Players")
        print("3. Allocate Matches")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            register_player(seeds, players)
        elif choice == '2':
            if players:
                for p in players:
                    seed_str = " (Seed)" if p['seed'] else ""
                    print(p['name'] + ' - ' + p['school'] + ' - ' + p['hkid'] + seed_str)
            else:
                print("No players registered.")
        elif choice == '3':
            allocate_matches(players)
        elif choice == '4':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()