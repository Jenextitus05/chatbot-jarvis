import speech recognition as aa
import pyttsx3
import pywhatkit
import datetime




listener=aa.recognizer()
machine=ppttsx3.init()


def talk(speech):
	machine.say(speech)

machine.runandWait()


def input_instruction():
	global instruction

try:

	with aa.microphone as origin()
	print("listening")
	speech=listener.listen(origin)



	instruction=listener.recognize_google(speech)
	if "Jarvis" in instruction:
		print("you said=",instruction)

except:

	print("Jarvis can't understand clearly")



def play_jarvis():


	instruction=input_instruction
	print("instruction")


	if "play" in instruction:


	song=instruction.replace("play"," ")
	talk("playing"+ song)
	pywhatkit.playonyt(song)


	elif "date" in instruction:

		date=datetime.datetime.now.strftime(%d/%m/%y);
		talk=("current time="+date)

	elif "time" in instruction:

		time=datatime.datatime.now.strftime(%I:%M:%S:%p)
		talk("current time = "+ time)

	elif "how are you ?" in instruction:

		talk("iam fine ,how you doing?")

	elif " what is your name" in instruction:

		talk("iam Jarvis. what can i do for you")

	elif "who is " in instruction:

		human=instruction.replace("who is"," ")
		info=wikipedia.summary(human,1)

		print(info)
		talk(info)

	else:
		print("repeat")

play_jarvis()


+
