print('------Soccer Player performance------')

team = []
while True:
	match_goals = []
	soccer_player={}
	soccer_player['total_goals']=0
	soccer_player['name'] = str(input('Player name:\n'))
	soccer_player['matches'] = int(input('Matches played:\n'))
		
	for c in range (0, soccer_player['matches']):
		goals = int(input(f'How many goals were scored in match {c+1}?'))
		match_goals.append(goals)
		
	soccer_player['goals'] = match_goals[:]
	soccer_player['total_goals'] = sum(match_goals)
	team.append(soccer_player.copy())
	answer = str(input('Continue? [y/n]')).strip().lower()[0]
	if answer in 'n':
		print('Finished')
		break

print('-' * 40)
print('cod  ', end='')

for i in soccer_player.keys():
    print(f'{i:<15}', end='')
print()
print('-' * 40)

for k, v in enumerate(team):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('-' * 40)

while True:
    search = int(input('Show data of which player?? (999 to stop) '))
    if search == 999:
        break
    if search >= len(team):
        print(f'ERROR! NO PLAYER WITH THIS CODE {search}!')
    else: 
        print(f' -- PLAYER DATA {team[search]["name"]}:')
        for i, g in enumerate(team[search]['goals']):
            print(f'    In the game {i+1} scored {g} goals.')
    print('-' * 40)

print('<< Come back soon >>')