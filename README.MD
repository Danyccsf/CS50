Citadele Battle
Made by Dany Valverde
November 2020

Game Instructions:

Objective:
The purpose of the game is to get the Sun objects that mean the release of a stone citadele 
which has been controlled by enemies forces.

- The executable file of the game is in the folder Run: New Unity Project.exe

The game has 3 levels of difficulty. Level 1 in the first floor.
The access to the superior levels is blocked until each level is get completed. 
The player has a gun to face the enemies tanks and hellicopters that control the citadele. 
In the place there are some health and ammo resources that player can collect to recharge them if necessary.
In each level the player have to both destroy all enemies and get the respective Sun to pass to the next level. 
The game ends in third level when the player destroys all enemies and gets the GoldSun.

I consider this game is as complex as (and distinct from) the games we have implemented in this course 
for the following reasons:

- I made a logic system to instantiated a bullet dinamically in this game and then take it off. 
  We made a bullet prefab and its script. To avoid consume too much memory, I added a life time for bullets so
  every time the player spawn a bullet he is going get a bullet from the pull of objects.
  We made a pooling manager and a script ObjectPoolingManager. Also, I limited amount of ammunition.

- I make a game controller script to control several aspects of the game: how long the player is alive,   
  check if the player is dead and send the message if he died or it is going to count the ammo and health of the player.

- I create an ammo crate and health crate objects to recharge the player with health and ammo.

- I made enemies so when the player collides with them, he is going to receive a force to make him propel back guards
  I implement a new system for this knockback effect and create and script called ForceReceiver.

- In the shootingenemy script I made a logic for a shooting distance. 
  The enemies are going to perform the shooting if we are close enough to the player.

- In the player script I have 2 things that can hurt the player: the enemy and the bullet.
- We made a logic for colliding the enemy. When the player collide with enemy decreases our health

- I made a logic for the enemy walks towards the player.
  We used the AI built-in mechanisms to work with navigation and navmesh (navigation match).
  I put some distance between the enemy and the player. The enemy stops because the player are far away from it.
  If the player moves close enough, it is going to shoot and move toward the player.
  The update method destination is only set if the enemy shoots otherwise it is not going towards the player
  In shooting enemy script I made a chasing distance that is only set if the agent is within that chase distance.

- Whenever the player kill enemy (health = 0), it is destroyed.
  In the enemy script we did a logic for calling OnKill method if health <= 0.

- In the game controller we check if we have 0 alive enemies. 
  That means we finish the level and I write a logic for showing a "You pass the level!" message.

- I made a logic for when the player dies. 
  To make the player loose I increase the damage that the bullets are giving.
  In the GameController script I check if the player has been killed.
  In the Enemy script I made the enemy stop moving or shooting if they notice that the player has been destroyed.
  If an enemy has been killed it no longer can hurt the player.
  In ShootingEnemy script, if the player is destroyed, he would not be able to shoot bullets or move.

- In the construction of the world I used Probuilder tools.

- I made a logic for pick up the Sun objects to completed the level.

- I implemented a pause function to the game.

- I oncluded a Music without copyright and sound effects for collisions.

According to the Specifications of the Final Project I accomplish the following:

- The game is made in Unity.

- The game is cohesive from start to finish letting the user to start fighting enemies to the goal of getting
  the Sun objects that means the victory and the release of the citadele.

- When the user press "esc" this feature let him to quit the game.

- The game has a StartState called Start to enter or exit the game.

- The game has a PlayState made by three levels of difficulty.

- The game has an EndState called Victory to return to StartState or to exit the game.

- The game genre is made to the end of a series of levels in the citadele with a definitive way of winning
  defeating all enemies and getting the GoldSun object and losing the game if we are defeated by enemies
  controlled by the computer.

- I used assets from Assets Store like tanks, the player gun and helicopter but the bulk of the game's logic
  is handwritten as I have explained above.


Thanks you very much.









