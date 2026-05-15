from class_demo import Person


def main():
	alice = Person("Alice", 30)
	bob = Person("Bob", 25)
	charlie = Person("Charlie", 40)

	people = [alice, bob, charlie]

	bob.change_name("Robert")

	for person in people:
		print(f"Name: {person.name}, Age: {person.age}")


if __name__ == "__main__":
	main()
