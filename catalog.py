import json, re
from pathlib import Path
books=json.loads(Path(__file__).with_name('books.json').read_text(encoding='utf8'))
curated_count=len(books)
for row in json.loads(Path(__file__).with_name('shelves.json').read_text(encoding='utf8')):
    labels=row['labels']
    row.update(tags=', '.join(labels[:3]),mood='',hint=f"Published in the {row['year']//10*10}s. Reader shelves include "+', '.join(labels[3:] or labels)+'.')
    books.append(row)
# Add hand-written clues to existing records, preserving their source IDs.
PROFILES={
'gb8442457': ('conflicting accounts', 'A wife disappears on her fifth wedding anniversary. Her diary and her husband’s account paint two very different pictures of the same marriage.'),
'gb22557272': ('memory gaps', 'A commuter invents a life for a couple she glimpses from the train. Then she sees something troubling and has to piece together a night she barely remembers.'),
'gb9736930': ('missing memories', 'Each morning a woman wakes with little memory of her adult life. A secret journal complicates the story she is told about herself.'),
'gb21686': ('island mystery', 'Two marshals arrive at an isolated hospital to investigate a disappearance. A storm closes in as the evidence becomes harder to trust.'),
'gb28187230': ('locked room', 'A journalist on a luxury cruise believes she has witnessed a passenger go overboard. The problem is that everyone on the ship is accounted for.'),
'gb23346377': ('old friendships', 'An unexpected invitation brings a writer to a glass house in the woods. She wakes in hospital trying to reconstruct what happened at the party.')
}
for b in books:
    if b['id'] in PROFILES:
        detail,b['hint']=PROFILES[b['id']]
        b['tags']='psychological thriller, suspense, '+detail
        b['mood']='twists'
        if b['id'] in ('gb8442457','gb22557272','gb9736930'):
            b['mood']+=' unreliable narrator'

EXTRA={
    'gb25883848': ('office rivals, slow burn, banter', 'Two executive assistants sit across from each other all day, turning every glance into a contest. Then a promotion opens up, and only one of them can win.'),
    'gb29367958': ('sports romance, slow burn, reluctant allies', 'After years of managing a famously uncommunicative football player’s life, his assistant finally quits. Then he turns up at her door with a request that goes well beyond her old job description.'),
    'gb20613920': ('tattoo studio, slow burn, workplace friction', 'A fresh start in Austin lands a woman a job in a tattoo shop. The first impression she makes on its prickly owner is spectacularly bad. Unfortunately, they’ll be seeing a lot of each other.'),
    'gb10583': ('supernatural horror, grief, small town', 'Behind a family’s new house in Maine, a path leads to a burial ground for neighborhood pets. An elderly neighbor knows where the path goes next. Includes child loss and animal death.'),
    'gb179780': ('supernatural horror, possession, creeping dread', 'An actress hears noises in the attic. Then her daughter begins behaving in ways that leave the doctors baffled. A priest wrestling with his own doubts is drawn into their home.'),
    'gb153025': ('supernatural horror, haunting, rock music', 'A retired rock star collects macabre objects. When he buys a dead man’s suit online, the ghost advertised with it turns out to be a particularly determined houseguest.'),
    'gb37034': ('supernatural horror, ghost story, isolation', 'A young solicitor travels to settle an estate in a house cut off by the tide. At the funeral, a solitary mourner catches his eye. Nobody wants to talk about her.'),
    'gb33547': ('supernatural horror, haunted house, occult', 'Four investigators enter a mansion to test whether the dead survive. A previous expedition ended in disaster, and one of the four knows exactly what it was like to be there.'),
}
for b in books:
    if b['id'] in EXTRA:
        b['tags'],b['hint']=EXTRA[b['id']]
PROFILES.update(EXTRA)

def normalized(q):
    return re.sub(r'[-‐‑–—]+',' ',q.casefold().replace('’',"'"))

def wants(q,pattern):
    for m in re.finditer(r'\b(?:'+pattern+r')\b',normalized(q)):
        if not re.search(r"(?:\bno|without|avoid|not|don't want|nothing) (?:a |any |too |very |really )?$",normalized(q)[:m.start()]):
            return True
    return False

SCARES=r'terrifying|terrified|frightening|scary|scare me|haunt me|nightmare inducing'
def scary(q):
    return wants(q,SCARES) and not re.search(r"\b(?:i am|i'm|i feel) terrified",normalized(q))

GENRES=('psychological thriller','cozy mystery','historical fiction','science fiction',
        'romantic comedy','thriller','mystery','romance','horror','fantasy','memoir',
        'biography','dystopia','poetry','historical romance','graphic novel','gothic')
def genre(q):
    q=re.sub(r'sci[ -]?fi\b','science fiction',normalized(q))
    for g in sorted(GENRES,key=len,reverse=True):
        if wants(q,g+'s?'):
            return g
    if scary(q) and not re.search(r'\b(?:no|avoid|without|not) horror',q):
        return 'horror'
    if wants(q,'enemies to lovers|friends to lovers'):
        return 'romance'
    return ''

def matches(b,g):
    names=set(b.get('labels',[]))|set(b['tags'].lower().split(', '))|{b['mood'].lower()}
    if 'romantic' in names: names.add('romance')
    if 'romance' in names and 'comedy' in names: names.add('romantic comedy')
    if 'graphic novels' in names: names.add('graphic novel')
    if 'dystopian' in names: names.add('dystopia')
    if 'fantasy' in b['hint'].lower() and 'labels' not in b: names.add('fantasy')
    return g in names


docs=[f"{b['mood']} {b['tags']}. {b['hint']} "+' '.join(b.get('labels',[])) for b in books]
