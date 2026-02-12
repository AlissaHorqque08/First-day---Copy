# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define mc = Character("Gwen", who_color="#bc7a7a", what_color="#e0a7a7")
define g = Character("Gwen", who_color="#bc7a7a", what_color="#ffcaca")
define e = Character("Evan", who_color="#96c2e3", what_color="#bee8f3")
define i = Character("Integra", who_color="#E6D875", what_color= "#F7E994")

define config.default_voice_volume=0.7
define config.default_music_volume=0.7
define config.default_sfx_volume=0.7
define default_pos = Position(xalign=0.5, yalign=5)
define correct_count = 0


transform default_size:
    zoom 0.5
transform evandefault_size:
    zoom 0.57

init python:
    config.auto_voice = "voice/{id}.mp3"

init python:
    class items:
        def __init__(self,name,image):
            self.name = name
            self.image = image

default item_list = []
# $item_list.append("item name")
# $item_list.remove("item name")

#if "item name" in item_list
#if "item name" not in item_list

#g "Uh-{w=0.05}{nw}" for an automatic skip dialogue

#ACT 1

#Scene 1
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene building with dissolve

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    mc "(I mentally recount all the job applications I submitted.)"

    g "One… two… three…"

    mc "(As someone who has a heavy digital footprint, finding interviews nowadays is basically finding gold.)"

    g "Ten… twenty… thirty…"

    mc "(But it’s not even my fault! God forbid someone has an opinion about the real problems in the industry,)"
    mc "(and how corruption destroys fun jobs and how we’re all born to be cogs to a greater form.)"

    mc "(Or maybe it’s all the videos I made about my yaoi ships, and how I would scream about who would top on TikTok. God forbid, a girl has an interest.)"

    g "One hundred… One fifty… Two hundred…"

    mc "(I applied everywhere. To looking at random job websites to social media! This one was probably from a shady poster, cause there’s no way I got hired at a place called “Sales.”)"
    mc "(Well, I'm willing to take anything, especially since even McDo's rejected me.)"
    mc "(Whatever this job is, I’m going to take it with an open mind and a clean slate. No longer will I have an opinion;)"
    mc "(I’ll just put on a mask to show how happy I am with this opportunity! It’s going to be great! Woo-hoo! )"
    mc "(Plus, this is the only job I could get out of two interviews and about three hundred job applications.)"
    mc "(I could really use that money for more merch of my OTP, and rent, of course.)"

#Scene 2
label enter_office:
    camera:
        perspective True

    scene bg main with dissolve
    show gwen normal at default_pos, default_size
    mc "(Entering the office, it’s exactly what I expected. This is going to be my life for the next few months, hopefully not years.)"
    mc "(This place looks soulless, people stuck in their small compartments as they work mindlessly. The smell is stale, yet nostalgic?)"

    show gwen dazed at default_pos, default_size
    mc"(Ugh, although this place is disgusting, and there’s trash everywhere, anyone could get used to it for the pay. Beggars can’t be choosers, right?)"
    mc "(All they need is a damn janitor to clean this nasty place.)"

    show gwen normal at default_pos, default_size
    mc "(To be frank, I didn’t have high expectations. Like, I didn’t expect to work at an office without cubicles, and where there are stupid motivational messages everywhere you turn, )"
    
    scene poster with dissolve
    mc "(But they don’t actually motivate you. “Ambition is the first step to the second step is action?!”)"
    mc "(What the hell does this even mean? They’re reaching out to try to connect to their workers, but they couldn’t even do this thing right!)"
    mc "(It’s like anything they do, they somewhat cheap out and make it worse for everyone.)"
    mc "( I can’t spend 8 hours here every day! Where am I gonna have the time to read manga?!)"

    scene bg main with dissolve
    show gwen normal at default_pos, default_size
    mc "(The more I think about it, the more I want to leave. Maybe it’s not too late.)"
    mc "(Just as I turn my heel to get back into that ridiculously long elevator ride, I hear a guy yell my name from afar, stopping me in my tracks.)"

    show gwen confuse at default_pos, default_size
    g "God-damn it."

    e "Gwen! Gwen!"
   
    show gwen normal at default_pos, default_size
    show evan wave smile:
        xpos 1512, evandefault_size
    window auto hide
    show gwen normal:
        subpixel True 
        pos (0.5, 5) 
        linear 0.41 pos (0.33, 0) 
    show evan wave smile:
        subpixel True 
        xpos 1530 
        linear 0.41 xpos 567 
    with Pause(0.51)
    show gwen normal:
        pos (0.33, 0) 
    show evan wave smile:
        xpos 567 
    window auto show
    mc "(Taking a deep breath, I turn slowly to the puppy-like man running at me full speed.)"
    
    show gwen fake:
        xpos 0.33, default_size
    g "I can hear you! No need to yell my name out loud."
    mc "(I don’t want these other freaks to know my name, especially since I’m the “new kid”.)"
    show gwen annoy:
        xpos 0.33, default_size
    mc "(Wait, crap, I’m meant to be nice. Ugh, this is gonna suck.)"

    show gwen annoy:
        subpixel True 
        xpos 0.33 
        linear 0.01 xpos 0.33 
        linear 0.63 xpos 0.33 
        linear 3.36 xpos 0.23 
    show evan kao:
        subpixel True 
        xpos 567 
        easein 0.64 xpos 333 
        ease 3.36 xpos 0 
    e "Welcome to the company! It’s so nice to see someone here my age, ya know?!"
    show gwen annoy:
        xpos 0.23 
    show evan kao:
        xpos 0

    show gwen normal:
        xpos 0.23, default_size
    g "Oh, yes! So glad to be here. Pleasure to meet you."
    
    show evan gen:
        subpixel True 
        xpos 0 
        ease 1.30 xpos 207 
        linear 0.48 xpos 207 
        ease_back 2.22 xpos 585 
    e "Sorry, sorry! Uhm, I don’t mean to get too excited!"
    show evan gen:
        xpos 585 
    
    show evan imright
    e "I’m Evan, nice to meet you! Uhm, I am your superioritor, haha… Ha.!"
    show evan smile
    e "I’m here to introduce you to this super cool prestigyousness job, this place is basically like a family, and you are our newest addition! Trust me, you’ll get comfortable in less than one, maybe three, maybe two days!"
    show evan closesmile
    show gwen fake:
        subpixel True 
        xpos 0.23 
        linear 0.01 xpos 0.23 
        ease2 1.99 xpos 0.35
    g "I’m looking forward to it!" 
    show gwen fake:
        xpos 0.35 
    
    mc "(This job is so ahh, and I haven’t even finished my first hour. Do it for the money, do it for the money.)"
    show evan uh
    e "Now this is a basic, easy sales job! You’re going to be our sales assistant!" 
    show evan gen
    e "I bet you won’t even need a walkthrough. You seem very impotent, my good pal! I can already see you getting your raise by next week."
    pause (1)
    show gwen normal
    g "Uh-{w=0.05}{nw}"
    show evan imright
    e "And I got 20/20 vision!"

    mc "(This guy is driving me nuts. If he’s got 20/20 vision, what the hell are his glasses even for!? And did he just call me impotent?)"
    mc "(Bet you ten, he doesn't even know what half of the words he's saying. If he doesn’t get away from me in the next five seconds, I'm throwing him out this damn window.)"

    show gwen annoy
    g "R-really? Wow, you think the CEO would let me have that, this early?"

    e "Oh, absolutely! My da-{w=0.05}{nw}"
    pause (3)
    show evan blank
    pause (2)
    show gwen scared
    mc "(What the hell?)"
    
    show gwen normal
    g "Anyone in there?"

    
    show gwen scared:
        subpixel True 
        xpos 0.35 
        linear 0.46 xpos 0.28 
    show evan blank:
        subpixel True 
        xpos 585 
        linear 0.48 xpos -36 
    g "shit.{w=0.05}{nw}"
    show gwen scared:
        xpos 0.28 
    show evan blank:
        xpos -36 

#Scenic cutscene, Not sure if this is necessary. // ASK JAYREN FOR EXTRA LINES IF HE'S FREE. he is free.
label evan:
    scene evanarm with vpunch
    g "Woah-!"
    e "You ok?" 
    g "I'm fine."
    mc "(Jesus, I'm lightheaded. How can someone so basic be so unpredictable, he's driving me nuts!)"
    e "Anyway, the CEO is a super kind guy, give him a wink, a nudge nudge and a firm handshake. All that and you got yourself a job for life! Suppose that's why you’re working here, right?"
    mc "(Oh, so they just take anyone? No wonder I got hired.)"
    e "Either way, each new hire does have to meet the CEO by the end of their shift; that guy loves close connections with his employees, I suppose! Guess it runs in the family!"
    mc "(Runs in the family? Explains his position, I guess. Does he want me to know he’s a nepo baby or not?)"
    mc "(Even worse for thought, the hell do you mean I have to meet with the big guy at the end? Crap, if I don’t lock in, I’m cooked.)"

# FIRST SCENE QUESTION.

label first_question:
    scene bg main
    show gwen scared:
        subpixel True xpos -0.04, default_size 
    show evan uh:
        subpixel True 
        xpos 90, evandefault_size
    
    show gwen scared:
        subpixel True 
        xpos -0.04
        linear 0.53 xpos -0.04 
    show evan uh:
        subpixel True 
        xpos 90 
        linear 0.48 xpos 639 
    e "Oh, now would you look at the time! Uhh, it’s one V on my watch!"
    show gwen scared:
        xpos -0.04 
    show evan uh:
        xpos 639 
    
    show evan smile
    e "You'd better get to work lickety-split! I’ll be around if you need my help, my good pal, good chum, old bread crumbs!"
    hide evan smile with dissolve
    
    show gwen dazed:
        subpixel True 
        xpos -0.04 
        linear 1.00 xpos 0.17 
    mc "(He keeps talking as he walks away, coming up with increasingly weird and convoluted nicknames until he’s out of earshot.)"
    with Pause(0.10)
    show gwen dazed:
        xpos 0.17 

    show gwen normal
    mc "(Rolling my eyes, I look back at the lifeless office once more. I feel eyes on me already, but it might be my anxiety acting up again. What should I do now?)"


    menu:
        "Get trained by Evan":
            jump training_evan
            
#TRAINING WITH EVAN

label training_evan:
    scene bg offices with dissolve
    show gwen normal: 
        xpos -0.23, default_size
    show evan closesmile:
        xpos 0.29, xzoom -1.0, evandefault_size
    show gwen normal:
        subpixel True 
        xpos -0.23 
        easein 2.00 xpos 0.01
    mc "(Well, if I’m going to lock in and actually get good, I should probably know what my job actually is. I absolutely don’t want to get fired in my first week, not before my pay at least.)"
    
    show evan closesmile:
        subpixel True 
        parallel:
            'evan closesmile'
            0.68
            'evan kao'
        parallel:
            xzoom -1.0 
            pause 0.2 xzoom 1.0
    show evan kao with Pause (0.2)
    mc "(I walk back to Evan and pat him on the back, failing to copy his naturally wide smile. As he turned away from his other coworkers, his eyes brightened as he opened his mouth. I cut him off pretty quickly, so I don’t have to hear his nonsense.)"
    with Pause (0.2)
    show evan imright
    show gwen fake
    g "Hey! So, you know how you said I was basically perfect for this job? Yeah, so I’m basically not. I could use some help learning the systems around here. Mind helping me out, ‘superioritor’…?"
    
    e "Me? Help you?"

    e "Yes! Absolutely! Right! I know how to help! That’s why I’m here, dude! I mean, girl! Never mind. We’re not friends, well, we are! But I am your superior, and I will help! Yes."

    mc "(Huh.. damn, was I zoning out again!? His rambling makes him so easy to tune out; either way, I doubt I’m missing anything important. I shake my head and try to focus once more.)"

    g "Yeah, totally. Ok, can we get to it? I want to be perfect at this on the first try."

    e "You will! Trust me, I’m the greatest. Let’s get going!"

label evan_whiteboard:
    scene bg whiteboard with dissolve
    show gwen normal:
        subpixel True xpos 0.32, default_size 
    show evan gen:
        subpixel True xpos -0.06, evandefault_size

    mc "(He leads me into a conference room, sits me down, and stands in front of the whiteboard. He started typing on his phone, chuckling at the screen, before writing down questions on the whiteboard.)"
    mc "(This isn’t training, it’s an interrogation! What the hell could I possibly be answering for? I JUST GOT HERE!)"

    show evan uh
    show gwen dazed
    mc "(He looked up from his phone, and his eyes widened. Was I glaring at him? I really need to stop doing that. He chuckled sheepishly before clearing his throat.)"

    show evan smile
    e "So, I have some questions for you to help you start off your journey!"

    e "What book would I read over and over?"
    
    menu:
        "East of Eden":
            jump wrong_first_evan    
        "One Flew Over the Cuckoo’s Nest":
            jump wrong_second_evan
        "An extended book of rules of mastery of SALES of the trade of the business of sales, 20 percent off":
            jump right_first_evan

label wrong_first_evan:
    show evan imright
    e "Ooh! Ain’t that a nice book? Got it recommended by a friend once. It made me kind of sad, though. Maybe I’m missing the message! I often do that with books. Give it a quick read and move on. For all I know, it could’ve changed my perspective on life!"

    jump second_intermission_evan

label wrong_second_evan:
    show evan smile
    e "Had to read once for middle school. They said I could choose any book from the library. I decided on that book. The first time I read it, I was estetic! Wow, a mental asylum book! Cool!" 
    show evan uh
    e "Read it, then I realized I could barely read."

    jump second_intermission_evan

label right_first_evan:
    show evan uh
    e "Wow! Do you really think I'm that obsessed with this office?"
    e "I mean, think about it! Would I spend thousands of hours each night studying the rules over and over again to make the CEO proud? Nooo!"
    show evan gen
    e "Well, yeah, but you'd do the same, right?"
    
    $correct_count += 1 
    jump second_intermission_evan

label second_intermission_evan:
    show evan smile
    e "Next! What is the one thing I am MOST afraid of?"
    menu:
        "CEO":
            jump wrong_third_evan
        "The dark":
            jump right_second_evan
        "Death":
            jump wrong_fourth_evan

label wrong_third_evan:
    show evan uh
    e "Him? Don’t be ridiculous. He’s the good man! Saving the world. Be serious. Why are you bringing him up anyway?"
    jump final_intermission_evan

label wrong_fourth_evan:
    show evan gen
    e "I mean, if you think about it with your brain, death is just another word for a super long nap, ain’t it? We shouldn’t be afraid!"
    jump final_intermission_evan

label right_second_evan:
    show evan uh
    e "Oh, absolutely! Got no idea why, but the thought of it makes me want to hurl. Who knows what’s inside the dark? Who’s inside it? Why inside it! I’m running out of W’s."
    $correct_count+=1 
    jump final_intermission_evan


label final_intermission_evan:
    show evan closesmile
    e "Finally, what is my earliest memory?"
    menu:
        "Coming in the office":
            jump right_third_evan
        "Being told no":
            jump wrong_fifth_evan
        "Getting lost in a country":
            jump wrong_sixth_evan

label wrong_fifth_evan:
    show evan uh
    e "No one’s ever really said no to me! Not even the big man! He just pats me on the head and tells me to get back to work."
    if correct_count >= 2:
        jump questions_right_evan
    else:
        jump questions_wrong_evan
label wrong_sixth_evan:
    show evan gen
    e "Never really been outside the country. I could imagine the sights are beautiful from what I see on my screensaver!"
    if correct_count >= 2:
        jump questions_right_evan
    else:
        jump questions_wrong_evan
label right_third_evan:
    show evan kao
    e "Yes! So nice to come in here as a child and see the workers working! It was Take Your Kid to Work Day, you get it. Even if I was two, I could remember it like it was yesterday!"
    $correct_count+=1
    
    if correct_count >= 2:
        jump questions_right_evan
    else:
        jump questions_wrong_evan

label questions_right_evan:
    show evan gen
    e "Wow, you sure do know a lot about me! Either that, or you’re just REALLY good at guessing. Guess you’re my biggest fan, aren't-cha!"

    show gwen normal
    g "Sorry, uhm, aren’t you meant to train me?"
    
    show evan uh
    e "Huh? Oh, yeah! Sure! Guess I can give you a run-through of that book from the company I was talking about earlier, eh? ‘An extended book of rules of mastery of SALES of the trade of the business of sales, 20 percent off,’ Hehe."

    jump result

label result:
    scene black with dissolve
    mc "(An hour passes, with him just teaching me how to work in sales. His voice is starting to sound like nails on a chalkboard, and we spent an unnecessary amount of time just talking about him.)"
    mc "(But eventually, he reaches this point of concentration and quietness as he watches me work and asks questions. Makes me wonder why he doesn’t act like this all the time. He’s way better this way! Best not to dwell on the unknown.)"

label good_ending:
    scene bg whiteboard with dissolve
    show gwen normal:
        subpixel True xpos 0.32, default_size 
    show evan gen:
        subpixel True xpos -0.06, evandefault_size
    e "That was great! You’re great! The big man’s gonna bless you soon, trust me! Oh, and if you need any more help, ask me at any time! See ya!"
    show evan closesmile:
        subpixel True 
        xpos -0.06 
        ease_back 2.88 xpos -0.61
    mc "(I wave goodbye as he left the room with more knowledge about this job, and a photo card, I guess.)"
    show evan closesmile:
        xpos -0.61 
    mc "(I hate to admit it, but I’m really warming up to this place)"
return

label questions_wrong_evan:
    show gwen angry
    g "Ugh, aren’t you meant to teach me!? What the hell are all these questions?"
    show evan kao
    e "I just got them from Google, the AI told me these are questions for you to get to know me!"
    g "I don’t CARE about you. I have a job to do, don’t I? So hurry up and teach me, idiot!"

    mc "(He stayed quiet, his eyes shocked. He sighed before nodding.)"

    show evan uh
    e "Right, I’m sorry."

label bad_result:
    scene black with dissolve
    mc "(We sat down beside each other, and he taught me how to work on the computer. A part of me feels terrible for the way I snapped at him, but another part of me doesn't care.)" 
    mc "(I need to get this done; I can’t get fired. Not like he’s gonna snitch either way. He’s too stupid for that.)"
    mc "(An hour passes of his sad little explanation, and the guilt catches up to me. Damn it, I shouldn’t be thinking this way. I cleared my throat as he finally went quiet.)"

label bad_ending:
    scene bg whiteboard with dissolve
    show gwen normal:
        subpixel True xpos 0.32, default_size 
    show evan uh:
        subpixel True xpos -0.06, evandefault_size
    g "Hey, I’m sorry about what I said earlier, ok? You’re not — You’re a good teacher."
    mc "(He nodded, his smile reappearing.)"
    show evan closesmile
    e "Thanks, it’s fine, I get it. Uhm, yeah!"
    e "It’s all good! I just gotta focus on my work! But it was nice talking to you, Gwen, catch you later, ok?"
    show gwen normal
    show evan closesmile:
        subpixel True 
        xpos -0.06 
        ease_back 2.88 xpos -0.61
    mc "(He leaves the room. He left happy, but I could still tell I hurt his feelings; he’ll put a mask over his sadness like a good employee.)"
    show evan closesmile:
        xpos -0.61 
    mc "(He won’t snitch. I’ll be fine for now.)"
return