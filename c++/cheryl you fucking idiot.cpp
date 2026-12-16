#include <iostream>
#include <string>

using std::cout;
using std::cin;
using std::string;
using std::endl;
int hour = 9;
int mins = 30;
int currAct = 0;
int location = 0;
int sleepy = 0;
int hungy = 0;
bool estrogenToday = false;
string newMessage = ""; // use clearer variable names please - Erin

string places[7] = { "your room", "the living room", "the kitchen", "the outside", "dreamworld", ":(", "the bathroom"};
string actions[7] = {
	"\n   1) Sleep\n   2) Go to living room\n   3) Play a game\n   4) Pet your sleeping cat\n   5) Jerk off", // room
	"\n   1) Go to your room\n   2) Go to kitchen\n   3) Scream\n   4) Go outside", // living room
	"\n   1) Eat food\n   2) Take your Estrogen\n   3) Go to living room\n   4) Go to bathroom", // kitchen
	"\n   1) Observe tree\n   2) Go back inside", // outside
	"\n   1) Frolic\n   2) Frolic\n   3) Wake up!", // dreamworld
	"\n   1) Suffer\n   2) Suffer\n   3) Suffer\n   4) Suffer", // hell(?)
	"\n   1) Look in mirror\n   2) Shit\n   3) Piss\n   4) Go to living room" };
bool bweh = true;

int main() {

	while (bweh) {
		cout << "\n\nBoredomQuest\n\n";
		cout << "________________\n" << newMessage << "You're in " << places[location] << ".\n"; // use << instead of +, this isnt python! - Erin
		cout << "It is currently " << std::to_string(hour) << ":" << std::to_string(mins) << ".\n";
		if (hour >= 20 || hour <= 4) { // use ||, not `or` because this isnt python - Erin
			cout << "It's your bedtime!!!\n\n";
		}
		if (hungy >= 4) {
			cout << "You're hungry!!!\n\n";
		}
		cout << "What do you do?" + actions[location] + "\n";
		cout << ">>> ";
		cin >> currAct;
		if (location == 0) { // room (use spaces between the start and contents of a comment - Erin)
			if (currAct == 1) { // sleep
				if (hour >=20 || hour <=4) {
					if (estrogenToday) {
						newMessage = "You go to sleep.\n\n";
						location = 4;
					}
					else {
						newMessage = "Take your estrogen first!!!!!!!!!!!!!!!!\n\n";
					}
				} else {
						newMessage = "It is still not your sleepy time yet.\n\n";
				}
			} else if (currAct == 2) { // go to living room
				location = 1;
				newMessage = "You go to the living room.\n\n";
				mins += 20;
			}
			if (currAct == 3) { // video game
				newMessage = "You play a pointless videogame about doing nothing substantial.\n\n";
				mins++;
				hungy++;
			}
			else if (currAct == 4) { // pet cat
				newMessage = "You pet your cat.\n\"Miaouw.\"\n\n";
				hour += 3;
				hungy++;
			}
			else if (currAct == 5) { // masturbation
				newMessage = "You jerk your shit cutesstyle.\n+1 CUMCOINS\n\n";
				hour += 5;
				hungy++;
			}
			else if (currAct == 67) {
				location = 5;
			}
		} else if (location == 1) { // living room
			if (currAct == 1) { // go to room
				location = 0;
				newMessage = "You go to your room.\n\n";
				mins += 20;
			}
			else if (currAct == 2) { // go to kitchen
				location = 2;
				newMessage = "You go to the kitchen.\n\n";
				mins += 20;
			}
			if (currAct == 3) { // scream
				newMessage = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA.\n\n";
				hour += 10;
				hungy++;
			}
			else if (currAct == 4) { // go outside
				location = 3;
				newMessage = "You go outside.\n\n";
				mins += 20;
			}
			else if (currAct == 67) {
				location = 5;
			}
		}
		else if (location == 2) { // kitchen
			if (currAct == 1) { // food
				if (hungy >= 4) {
					newMessage = "You eat.\n\n";
					hungy = 0;
					hour += 2;
					mins += 30;
				}
				else {
					newMessage = "You are not hungry enough.\n\n";
				}
			}
			else if (currAct == 2) { // estrogen
				if (!estrogenToday) 
				{
					estrogenToday = true;
					newMessage = "You took your Estrogen!! Good girl.\n\n";
					mins += 15;
				}
				else {
					newMessage = "You've already taken your estrogen!!\n\n";
				}
			}
			if (currAct == 3) { // go to living room
				location = 1;
				newMessage = "You go to the living room.\n\n";
				mins += 20;
			}
			if (currAct == 4) { // go to bathroom
				location = 6;
				newMessage = "You go to the bathroom.\n\n";
				mins += 20;
			}
			else if (currAct == 67) {
				location = 5;
			}
		}
		else if (location == 3) { // outside
			if (currAct == 1) { // tree
				newMessage = "Yyyyyyup. That's a tree.\n\n";
				hour += 4;
				hungy++;
			}
			else if (currAct == 2) { //go to inside
				location = 1;
				newMessage = "You go back inside.\n\n";
				mins += 20;
			}
			else if (currAct == 67) {
				location = 5;
			}
		}
		else if (location == 4) { // dream
			if (currAct == 1 || currAct == 2) { // frolick
				newMessage = "You frolic ^_^ :D ^w^ :3.\n\n";
			}
			else if (currAct == 3) { // wakey
				location = 0;
				newMessage = "You wake up.\n\n";
				hungy++;
				hour = 9;
				mins = 30;
			}
			else if (currAct == 67) {
				location = 5;
			}
		}
		else if (location == 6) { // bathroom
			if (currAct == 2 or currAct == 3) { // does this really need a comment? - Erin
				newMessage = "You let out your bodily fluids grossstyle.\n\n";
				hungy++;
				hour += 4;
			}
			else if (currAct == 1) { // mirror
				newMessage = "Yyyyyyup. That's a girl.\n\n";
				mins += 15;
			}
			if (currAct == 4) { // go to living room
				location = 1;
				newMessage = "You go to the living room.\n\n";
				mins+=20;
			}
			else if (currAct == 67) {
				location = 5;
			}
		}

		if (mins >= 60) {
			mins -= 60;
			hour++;
		}
		if (hour >= 24) {
			hour -= 24;
		}

	}
}
