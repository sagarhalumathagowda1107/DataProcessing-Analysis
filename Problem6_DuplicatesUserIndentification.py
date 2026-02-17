user_ids = ["user1", "user2", "user1", "user3", "user1", "user3"]

user_count = {}

# Count user ID occurrences
for user in user_ids:
    if user in user_count:
        user_count[user] += 1
    else:
        user_count[user] = 1

# Display duplicates
for user in user_count:
    if user_count[user] > 1:
        print(f"{user} → {user_count[user]} times")
