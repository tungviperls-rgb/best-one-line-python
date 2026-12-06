print((t:='\n'.join(''.join('* '[x&y>0] for x in range(32)) for y in range(32)))+f"\n{t.count('*')} stars = 3^5")
