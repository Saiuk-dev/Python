# GLOBAL SCOPE
x = "Global variable"

def outer():

    # ENCLOSING SCOPE
    x = "Enclosing variable"

    def inner():

        # LOCAL SCOPE
        x = "Local variable"
        print("Local:", x)

        # Access enclosing variable
        print("Enclosing:", outer_x)

        # Access global variable
        print("Global:", global_x)

        # BUILT-IN SCOPE
        print("Built-in:", len("Python"))

    # Store references to demonstrate enclosing and global scopes
    global global_x
    global_x = "Global variable"
    outer_x = x

    inner()

outer()