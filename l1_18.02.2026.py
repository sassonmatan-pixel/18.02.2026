"""
# Actors in Marvel Cinematic Universe (Main Avengers)
actors_mcu = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Chris Hemsworth",
    "Mark Ruffalo",
    "Scarlett Johansson",
    "Jeremy Renner",
    "Tom Hiddleston",
    "Benedict Cumberbatch",
    "Paul Rudd",
    "Brie Larson",
    "Chadwick Boseman"
}

# Actors in DC Extended Universe
actors_dceu = {
    "Henry Cavill",
    "Ben Affleck",
    "Gal Gadot",
    "Jason Momoa",
    "Ezra Miller",
    "Ray Fisher",
    "Margot Robbie",
    "Will Smith",
    "Jared Leto",
    "Zachary Levi"
}

# Actors who have done superhero movies in general (including non-MCU/DCEU)
actors_superhero = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Christian Bale",  # Batman (Dark Knight Trilogy)
    "Tobey Maguire",  # Spider-Man
    "Andrew Garfield",  # Spider-Man
    "Hugh Jackman",  # X-Men
    "Patrick Stewart",  # X-Men
    "Ian McKellen",  # X-Men
    "Ryan Reynolds",  # Deadpool
    "Michael Keaton",  # Batman
    "Ben Affleck",
    "Gal Gadot"
}

print("\n🦸 Actors in Marvel Cinematic Universe:")

print("\n🦇 Actors in DC Extended Universe:")


print("\n🎭 Actors in superhero movies (any franchise):")

print("\n❓ Are there any actors in BOTH MCU and DCEU?")

print("\n❓ Actors in superhero movies but NOT in MCU?")

print("\n❓ Is the DCEU set a subset of any superhero actors?")

print("\n❓ Actors ONLY in MCU (not in other franchises)?")

print("\n❓ Is all_superhero_actors a superset of DCEU?")
"""
# Actors in Marvel Cinematic Universe (Main Avengers)
actors_mcu = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Chris Hemsworth",
    "Mark Ruffalo",
    "Scarlett Johansson",
    "Jeremy Renner",
    "Tom Hiddleston",
    "Benedict Cumberbatch",
    "Paul Rudd",
    "Brie Larson",
    "Chadwick Boseman"
}

# Actors in DC Extended Universe
actors_dceu = {
    "Henry Cavill",
    "Ben Affleck",
    "Gal Gadot",
    "Jason Momoa",
    "Ezra Miller",
    "Ray Fisher",
    "Margot Robbie",
    "Will Smith",
    "Jared Leto",
    "Zachary Levi"
}

# Actors who have done superhero movies in general (including non-MCU/DCEU)
actors_superhero = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Christian Bale",  # Batman (Dark Knight Trilogy)
    "Tobey Maguire",  # Spider-Man
    "Andrew Garfield",  # Spider-Man
    "Hugh Jackman",  # X-Men
    "Patrick Stewart",  # X-Men
    "Ian McKellen",  # X-Men
    "Ryan Reynolds",  # Deadpool
    "Michael Keaton",  # Batman
    "Ben Affleck",
    "Gal Gadot"
}

print(actors_mcu)
print(actors_dceu)

#print("\n🎭 Actors in superhero movies (any franchise):")
print(actors_superhero | actors_dceu |actors_superhero)

#print("\n❓ Are there any actors in BOTH MCU and DCEU?")
print(actors_superhero & actors_dceu)


#print("\n❓ Actors in superhero movies but NOT in MCU?")
print(actors_superhero - actors_mcu)

#print("\n❓ Is the DCEU set a subset of any superhero actors?")
print(actors_superhero <= actors_dceu)

#print("\n❓ Actors ONLY in MCU (not in other franchises)?")
print(actors_mcu - actors_superhero - actors_dceu)

#print("\n❓ Is all_superhero_actors a superset of DCEU?")
print(actors_superhero >= actors_dceu)



"""
# Languages good for Web Development
languages_web = {
    "JavaScript",
    "TypeScript",
    "Python",
    "PHP",
    "Ruby",
    "Go",
    "Java",
    "C#"
}
# Languages good for Data Science/Machine Learning
languages_data_science = {
    "Python",
    "R",
    "Julia",
    "Scala",
    "MATLAB",
    "Java",
    "SQL"
}
# Languages good for System Programming
languages_systems = {
    "C",
    "C++",
    "Rust",
    "Go",
    "Zig",
    "Assembly"
}
# Languages good for Mobile Development
languages_mobile = {
    "Swift",
    "Kotlin",
    "Java",
    "Dart",
    "JavaScript",
    "C#"
}
print("\n🌐 Languages for Web Development:")
print(sorted(languages_web))
print("\n📊 Languages for Data Science:")
print(sorted(languages_data_science))
print("\n⚙️  Languages for System Programming:")
print(sorted(languages_systems))
print("\n📱 Languages for Mobile Development:")
print(sorted(languages_mobile))


print("\n❓ Which languages are good for BOTH Web AND Data Science?")

print("\n❓ Languages that can do Web, Mobile, OR Data Science?")

print("\n❓ Languages ONLY for System Programming (not web/mobile/data)?")

print("\n❓ Which languages work for Web but NOT Mobile?")

print("\n❓ Is 'Python' in the web development set?")

print("\n❓ The ultimate polyglot language (in ALL four categories)?")

print("\n❓ Is modern_web a PROPER subset of web languages (PROPER = smaller, not equal)?")
"""

#Languages good for Web Development
languages_web = {
    "JavaScript",
    "TypeScript",
    "Python",
    "PHP",
    "Ruby",
    "Go",
    "Java",
    "C#"
}
# Languages good for Data Science/Machine Learning
languages_data_science = {
    "Python",
    "R",
    "Julia",
    "Scala",
    "MATLAB",
    "Java",
    "SQL"
}
# Languages good for System Programming
languages_systems = {
    "C",
    "C++",
    "Rust",
    "Go",
    "Zig",
    "Assembly"
}
# Languages good for Mobile Development
languages_mobile = {
    "Swift",
    "Kotlin",
    "Java",
    "Dart",
    "JavaScript",
    "C#"
}

print("\n🌐 Languages for Web Development:")
print(sorted(languages_web))
print("\n📊 Languages for Data Science:")
print(sorted(languages_data_science))
print("\n⚙️  Languages for System Programming:")
print(sorted(languages_systems))
print("\n📱 Languages for Mobile Development:")
print(sorted(languages_mobile))


#print("\n❓ Which languages are good for BOTH Web AND Data Science?")
print(languages_web & languages_data_science)

#print("\n❓ Languages that can do Web, Mobile, OR Data Science?")
print(languages_web | languages_data_science | languages_mobile)

#print("\n❓ Languages ONLY for System Programming (not web/mobile/data)?")
print(languages_systems - languages_data_science - languages_mobile - languages_web)

#print("\n❓ Which languages work for Web but NOT Mobile?")
print(languages_web - languages_mobile)

#print("\n❓ Is 'Python' in the web development set?")
print("Python" in languages_web)

#print("\n❓ The ultimate polyglot language (in ALL four categories)?")
print(languages_web & languages_data_science & languages_mobile & languages_systems)

#modern_web = {"JavaScript", "TypeScript", "Python"}
#print("\n❓ Is modern_web a PROPER subset of web languages (PROPER = smaller, not equal)?")
modern_web = {"JavaScript", "TypeScript", "Python"}
print(modern_web < languages_web)