# Python program to display a photo gallery in the terminal
print('-' * 34)
print('\nWelcome to my Python Photo Gallery\n')
print('-' * 34 + '\n')

person_face = '(^_^)'
person_arms = '>-|-<'
person_legs = '_/ \_'

frame = '||'

cat_top = '(\'.\')__/'
cat_bottom = '    //\\\\'

space = ' '

# People photo
print(frame + '=============' + frame)
print(frame, person_face, person_face, frame)
print(frame, person_arms, person_arms, frame)
print(frame, person_legs, person_legs, frame)
print(frame + '=============' + frame)

# Family photo
print(person_face + space * 10 + person_face)
print(person_arms, cat_top, person_arms)
print(person_legs, cat_bottom, person_legs)

# Cat photo
print(frame + '==========' + frame)
print(frame, cat_top, frame)
print(frame, cat_bottom, frame)
print(frame + '==========' + frame)