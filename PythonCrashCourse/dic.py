alien_0 = {'color':'green', 'points': 5}
print(alien_0)

alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)
print(f"the alien is {alien_0['color']}.")
alien_0['color'] = 'yellow'
print(f"The alien is now {alien_0['color']}.")

alien_0 = {'x_position':0, 'y_position':25, 'speed':'medium'}
print(f"Original position:{alien_0['x_position']}")


# Move the alien to the right.
# Determine how far to move the alien based on its current speed.

if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    # this must be a fast alien
    x_increment = 3

    # The new alien position is the old position plus the new increment.
    alien_0['x_position'] = alien_0['x_position'] + x_increment

    print(f"New position:{alien_0['x_position']}")

    alien_0['speed'] = 'fast'
    print(alien_0)

favorite_lanuages = {
        'jen':'python',
        'sarah': 'c',
        'edward':'rust',
        'phil':'python'
    }

language = favorite_lanuages ['sarah'].title()
print(f"sarah's favorite language is {language}.")


alien_0 = {'color':'green', 'speed':'slow'}
point_value = alien_0.get('points', 'no point value assgined.')
print(point_value)

print(favorite_lanuages[1][1])
