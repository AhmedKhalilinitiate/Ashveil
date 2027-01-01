// TEST ONLY. Attach to the page in an isolated browser before slot loading.
// Replace with direct call sites after shared-source handoff.
;(() => {
  const codec=decode, pay=reward, evadeCheck=dodgeTest, hunt=firstHunt, pause=menu, hudBase=hudText
  decode=function(raw,k){
    const a=codec(raw,k)
    const bell=SunfallBell.read(JSON.parse(raw).bell,a)
    if(bell) a.bell=bell
    return a
  }
  reward=function(m,boss){
    pay(m,boss)
    BellJournal.credit(m)
  }
  dodgeTest=function(m,zones){
    const before=evade
    evadeCheck(m,zones)
    if(before && !evade) BellJournal.perfect(m)
  }
  firstHunt=()=>BellJournal.beat(hunt())
  hudText=function(){
    hudBase()
    if(goal.classList.contains('first-hunt') && firstHunt()?.bell){
      const heading=goal.querySelector('small')
      if(heading) heading.textContent='Sunfall • The lost keeper'
    }
  }
  menu=function(page){
    pause(page)
    const cards=panel.querySelector('.pause-grid')
    if(cards && menuPage==='journey' && !duel)
      cards.insertAdjacentHTML('afterbegin',BellJournal.card())
  }
})()
