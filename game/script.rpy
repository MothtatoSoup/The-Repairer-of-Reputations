# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Rue = Character("Rue")
define Louis = Character("Louis")
define Cheif = Character("Cheif")

define interacts = 0
define playInt = 0
define manuInt = 0

#imgbutts for beginning scene
screen theDoor:
    imagebutton:
        xanchor 0.5
        yanchor 0.5
        xpos 0.5
        ypos 0.28
        idle "playph_idle.png"
        hover "playph_hover.png"
        action Return("openTheDoor")
# imgbuttons for apartment

screen play_int:
    imagebutton:
        xanchor 0.5
        yanchor 0.5
        xpos 0.5
        ypos 0.28
        idle "playph_idle.png"
        hover "playph_hover.png"
        action Return("play")

screen manu_int:
    imagebutton:
        xanchor 0.5
        yanchor 0.5
        xpos 0.9
        ypos 0.28
        idle "manuph_idle.png"
        hover "manuph_hover.png"
        action Return("manu")

screen apart_ints: # to show multiple screens
    use play_int
    use manu_int




# The game starts here.

label start:
    window hide
    scene bg dream
    call screen theDoor

    #jump hilardapartStart #debug stuff

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
label openTheDoor:
    scene bg doorOpen
    pause 1.0
    window show
    "Along the shore the cloud waves break,\nThe twin suns sink behind the lake"
    "The shadows lengthen\nIn Carcosa."
    "Strange is the night where black stars rise,\nAnd strange moons circle through the skies"
    "But stranger still is\nLost Carcosa."
    
    "Songs that the Hyades shall sing,\nWhere flap the tatters of the King,"
    "Must die unheard in\nDim Carcosa."
    "Song of my soul, my voice is dead;\nDie thou, unsung, as tears unshed"
    "Shall dry and die in\nLost Carcosa."
    "..."
    "???" ".... Rue"
    "???" "Rue..?"

    window hide


label hawbstreet:
    scene bg StreetHawberk with dissolve
    pause 0.5
    window show

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # "Narration"
    #show CheifPlaceholder
    # "Narrator" "Talking"

    # show eileen happy

    # These display lines of dialogue.

    show cheif at left
    Cheif "Rue?!"

    show rue at right
    Rue "Wha- Huh"

    Rue "Sorry. spaced out."

    Cheif "You've been doing that alot lately. Are you okay-"

    Rue "Yes."

    Cheif "..Right"

    "???" "Ah! I see it now!"

    scene bg hilarddrag
    window hide
    pause 0.5
    window show
    "Hildred" "You have seized the throne and the empire." 
    "Hildred" "Woe!\nWoe to you who are crowned with the crown of the King in Yellow!"

    scene bg streethawberk

    show rue  at right
    show cheif  at left
    Rue "The King in yellow....?"

    show louis
    "???" "Oh god... Hildred..."
    Rue "You know him?"
    Louis "Y-Yes, I'm his cousin."
    Cheif "Louis right? You were mighty brave calling us"
    Cheif "I know it must've been hard, him being your cousin and all-"
    Louis "Don't patronize me I'm not a child"

    Rue "Do you have any idea what happend?"
    Louis "well I know he took a fall from a horse, rattled his brain a bit but the doctors checkd him out and sdaid he wasd fine.\nHe didn't show any signs of any sort of madness"
    Louis "Then he started raving over some play, i don't know what play exactly he never said, but I think it's about a King" 
    Rue "..."
    Louis "next thing I know he thinks he's the aire to some throne and tells me to sign some document of 'abdication' or whatever he called it"

    Cheif "Why didn't you call then?"
    Louis "W-well I-T... I just thought... he was acting? Or that's what I tried to think anyway..."
    Louis "... You had a point Cheif. It does take bravery to call your family Mad. Bravery I didn't have then"

    menu:
        "It might be worth checking out the play":
            jump letsSearch
        "I just wanna go home":
            jump home


label letsSearch:

    Rue "... I want to see this play. It could be connected."
    Louis "he likley kepts it in his apartment. I have a spare key."
    Cheif "Great! Let's go"

    window hide


label hilardapartStart:
    $ interacts = 0
    scene bg apartment with dissolve
    pause 0.5
    window show

    Cheif "So this is his apartment huh?"
    Louis "It's worse than the last time I was here..."
    Rue "..."
    Rue "Lets look around"

label hilardApartSearch:
    scene bg apartment
    while interacts < 2:
        call screen apart_ints

        if _return == "play":
            if playInt == 0:
                "The King in yellow play woah"
                $ interacts += 1
                $ playInt = 1
            else:
                "You've already looked at this"

        elif _return == "manu":
            if manuInt == 0:
                "The Imperial Dynasty of America rahhhhhhh"
                $ interacts += 1
                $ manuInt = 1
            else:
                "You've already looked at this"
    
    jump end

label home:
    scene bg home
    "You went home"
    return

label end:
    
    "The End"
    
    return
    




#label choices:
#   Rue "Skibidi"

#menu:
#   "...":
#      jump choice1a
# "Sigma":
#    jump choice1b

#label choice1a:
#   Rue "You don't get me"
#  jump choice1_common

#label choice1b:
#   Rue "Yippeee"
#  jump choice1_common

#label choice1_common:
#   Rue "Good bye"

#  return # ends game
