'''
A Healthcare script which will alert u, when u're condition become dangreous 
'''
user = input('Enter your name : ')

askuserbp = int(input('Enter your current blood printeasure : '))
# askuserchorestol = input('Enter your current chorestol : ')
# askusersugar = input('Enter your current sugar : ')

# avgbp = '120'
# avgsugar = '70-90'
# avgchortisol = '200'

# Low: Generally considered less than 90/60 mmHg
# .Normal: < 120 systolic AND < 80 diastolic.
# Elevated: 120 – 129 systolic AND < 80 diastolic.
# Stage 1 High: 130 – 139 systolic OR 80 – 89 diastolic.
# Stage 2 High: ≥ 140 systolic OR ≥ 90 diastolic.

def bpcalfunc():
    if (askuserbp == '120-125'):
        print(f'Dear {user} your bp is kinda okay ! :')
    
    elif (askuserbp <= 120 and askuserbp <= 80):
        print(f'Dear {user} your bp is normal/diastolic :')

    elif (askuserbp == '120-129' and askuserbp <= 80):
        print(f'Dear {user}, your bp is Elevated : , TIP: Take Deep breathing : ')

    elif (askuserbp == '130-139' and askuserbp == 80-89):
        print(f'Dear ({user}), your bp is on Stage 1 : , TIP: Take your Emergency medicane or consult your doctor')

    elif (askuserbp >= 140 and askuserbp >= 90):
        print(f'Dear ({user}), your bp is on Stage 2 : , TIP: Take Deep breathing , Emergency tablet , or consult the nearest emergency hospital : ')

    else:
        print(f'Something went wrong! Dear {user} try again :')

    return bpcalfunc

bpcalfunc()


