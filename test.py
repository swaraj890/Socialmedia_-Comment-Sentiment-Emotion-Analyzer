import instaloader

L = instaloader.Instaloader()

# Login with your Instagram credentials
username = 'teamprojectmate@yahoo.com'
password = '9583447001'

L.login(username, password)

# Load post using shortcode
shortcode = "DH8j45Io4J8"
post = instaloader.Post.from_shortcode(L.context, shortcode)

# Extract and print comments
print(f"Post URL: {post.url}")
print("\nComments:\n")

for comment in post.get_comments():
    print(f"{comment.owner.username}: {comment.text}")
