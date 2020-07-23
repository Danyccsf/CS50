--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

GAME_OBJECT_DEFS = {
    ['switch'] = {
        type = 'switch',
        texture = 'switches',
        frame = 2,
        width = 16,
        height = 16,
        solid = false,
        consumable = false,                     --* keep the switch in the room after collision with player
        defaultState = 'unpressed',
        states = {
            ['unpressed'] = {
                frame = 2
            },
            ['pressed'] = {
                frame = 1
            }
        }
    },
    ['pot'] = {                                 --* add the pot object to the game 
        type = 'pot',
        texture = 'tiles',
        frame = 33,
        width = 16,
        height = 16,
        solid = true,
        consumable = false,
        defaultState = 'normal',
        states = {
            ['normal'] = {
                frame = 33
            }
        }
    },
    ['heart'] = {                               --* add the heart object to the game
        type = 'heart',
        texture = 'hearts',
        frame = 5,
        width = 16,
        height = 16,
        solid = false,
        consumable = true,                  
        scale = 0.75,                           --* scale size of heart object
        defaultState = 'normal',
        states = {
            ['normal'] = {
                frame = 5
            }
        }
    }
}