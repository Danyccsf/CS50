--[[
    GD50
    Super Mario Bros. Remake

    -- LevelMaker Class --

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

LevelMaker = Class{}

function LevelMaker.generate(width, height)
    local tiles = {}
    local entities = {}
    local objects = {}

    haskey = false                                                      --* indicates if player has a key                    
    local key = false                                                   --* indicates if there is a key
    local lock = false                                                  --* indicates if there is a lock block
    local objectColor = math.random(1, 4)                               --* selects randomly a color for key, block, post and flag
    local postPos = math.random (width -2, width - 4)                   --* initialize a x position for a goal post
    local keyPos = math.random(15, width - 15)                          --* random x position for the key
    local lockPos = keyPos + math.random(-14, 14)                        --* x position for the lock block follow the key position

    local tileID = TILE_ID_GROUND
    
    -- whether we should draw our tiles with toppers
    local topper = true
    local tileset = math.random(20)
    local topperset = math.random(20)

    -- insert blank tables into tiles for later access
    for x = 1, height do
        table.insert(tiles, {})
    end

    -- column by column generation instead of row; sometimes better for platformers
    for x = 1, width do
        local tileID = TILE_ID_EMPTY
        
        -- lay out the empty space
        for y = 1, 6 do
            table.insert(tiles[y],
                Tile(x, y, tileID, nil, tileset, topperset))
        end

        -- chance to just be emptiness                                                                          
        if math.random(7) == 1 
            and x ~= 1 and x ~= 2                                           --* ensures initial solid ground position for player
            and x ~= lockPos                                                --* ensures solid ground postionn for lock block
            and x ~= postPos then                                           --* ensures solid ground postionn for goal post
            for y = 7, height do

                if x == width - 1 and x == width - 2 then                               
                    tileID = TILE_ID_GROUND
                table.insert(tiles[y],
                    Tile(x, y, tileID, y == 7 and topper or nil, tileSet, topperset))
                else
                    tileID = TILE_ID_EMPTY
                table.insert(tiles[y],
                    Tile(x, y, tileID, nil, tileset, topperset))
                end

            end
        else
            tileID = TILE_ID_GROUND

            local blockHeight = 4

            for y = 7, height do
                table.insert(tiles[y],
                    Tile(x, y, tileID, y == 7 and topper or nil, tileset, topperset))
            end

            -- chance to generate a pillar                                 
            if math.random(8) == 1 
                and x ~= lockPos                                            --* avoids to generate a pillar on lock block x position
                and x ~= postPos                                            --* avoids to generate a pillar on goal post x position
                and x ~= keyPos then                                        --* avoids to generate a pillar on key x position
                blockHeight = 2
                
                -- chance to generate bush on pillar
                if math.random(8) == 1 then
                    table.insert(objects,
                        GameObject {
                            texture = 'bushes',
                            x = (x - 1) * TILE_SIZE,
                            y = (4 - 1) * TILE_SIZE,
                            width = 16,
                            height = 16,
                            
                            -- select random frame from bush_ids whitelist, then random row for variance
                            frame = BUSH_IDS[math.random(#BUSH_IDS)] + (math.random(4) - 1) * 7
                        }
                    )
                end
                
                -- pillar tiles
                tiles[5][x] = Tile(x, 5, tileID, topper, tileset, topperset)
                tiles[6][x] = Tile(x, 6, tileID, nil, tileset, topperset)
                tiles[7][x].topper = nil
            
            -- chance to generate bushes                                                
            elseif math.random(8) == 1 then                               
                table.insert(objects,
                    GameObject {
                        texture = 'bushes',
                        x = (x - 1) * TILE_SIZE,
                        y = (6 - 1) * TILE_SIZE,
                        width = 16,
                        height = 16,
                        frame = BUSH_IDS[math.random(#BUSH_IDS)] + (math.random(4) - 1) * 7,
                        collidable = false
                    }
                )
            end
                                                            
            if math.random(8) == 1 then                                    --* generates a key
                if not key then                        
                    table.insert(objects,
                        GameObject {
                            texture = 'keys',
                            x = keyPos * TILE_SIZE,
                            y = (blockHeight - 2) * TILE_SIZE,
                            width = 16,
                            height = 16,
                            frame = objectColor,                            --* takes the random colors for a key
                            consumable = true,
                            solid = false,

                            onConsume = function(player, object)
                                gSounds['pickup']:play()
                                player.score = player.score + 350           --* add 350 points to score
                                player.playerPickupKey = true
                                haskey = true
                            end
                        }
                    )
                end
                key = true
                
                if not lock then                                            --* generates a lock block
                    table.insert(objects,
                        GameObject {
                            texture = 'locks',
                            x = lockPos * TILE_SIZE,
                            y = (blockHeight - 4) * TILE_SIZE,
                            width = 16,
                            height = 16,
                            frame = objectColor,                            --* takes the same random colors for a lock block
                            hit = false,
                            consumable = true,
                            solid = true,
                            objDisappear = false,                               

                            onCollide = function(obj)                                
                                if not obj.hit then                         --* spawn a post if we have already hit the block    
                                    if haskey then
                                        gSounds['pickup']:play()
                                        obj.consumable = true
                                        obj.hit = true
                                        obj.objDisappear = true             --* dissapears the lock block after player hit it

                                        local posts = GameObject {   
                                            texture = 'posts',
                                            x = postPos * TILE_SIZE,
                                            y = (height - 7) * TILE_SIZE,
                                            width = 8,
                                            height = 48,
                                            frame = objectColor,            --* Takes the corresponding random colors from lock blocks
                                            consumable = true,
                                            solid = false,
    
                                            onConsume = function(player, object)
                                                gSounds['powerup-reveal']:play()
                                                player.score = player.score + 500       --* add 350 points to score
                                                haskey = false
                                                gStateMachine:change('play', {
                                                    score = player.score, lastmapWidth = width
                                                })
                                            end
                                        }
                                                                            
                                        local flags = GameObject {          --* spawn a flag if we have already hit the block
                                            texture = 'flags',
                                            x = postPos * TILE_SIZE + 8,
                                            y = (height - 7) * TILE_SIZE,
                                            width = 16,
                                            height = 10,
                                            frame = 2 * objectColor - 1,    --* Takes the corresponding random colors from lock blocks
                                            consumable = true,
                                            solid = false,
    
                                            onConsume = function(player, object)
                                                gSounds['powerup-reveal']:play()
                                                player.score = player.score + 500       --* add 500 points to score
                                                haskey = false
                                                gStateMachine:change('play', {
                                                    score = player.score, lastmapWidth = width
                                                })
                                            end
                                        }
                                        table.insert(objects, posts)
                                        table.insert(objects, flags)
                                    else
                                        gSounds['empty-block']:play()
                                    end
                                end
                            end
                        }
                    )
                    lock = true
                end                                                    
            end

            -- chance to spawn a block
            if math.random(10) == 1 
                and x ~= lockPos                                            --* avoids to generate a lock block in the same column
                and x ~= keyPos then                                        --* avoids to generate a key in the same column   
                table.insert(objects,

                    -- jump block
                    GameObject {
                        texture = 'jump-blocks',
                        x = (x - 1) * TILE_SIZE,
                        y = (blockHeight - 1) * TILE_SIZE,
                        width = 16,
                        height = 16,

                        -- make it a random variant
                        frame = math.random(#JUMP_BLOCKS),
                        collidable = true,
                        hit = false,
                        solid = true,

                        -- collision function takes itself
                        onCollide = function(obj)

                            -- spawn a gem if we haven't already hit the block
                            if not obj.hit then

                                -- chance to spawn gem, not guaranteed
                                if math.random(5) == 1 then

                                    -- maintain reference so we can set it to nil
                                    local gem = GameObject {
                                        texture = 'gems',
                                        x = (x - 1) * TILE_SIZE,
                                        y = (blockHeight - 1) * TILE_SIZE - 4,
                                        width = 16,
                                        height = 16,
                                        frame = math.random(#GEMS),
                                        collidable = true,
                                        consumable = true,
                                        solid = false,

                                        -- gem has its own function to add to the player's score
                                        onConsume = function(player, object)
                                            gSounds['pickup']:play()
                                            player.score = player.score + 100
                                        end
                                    }
                                    
                                    -- make the gem move up from the block and play a sound
                                    Timer.tween(0.1, {
                                        [gem] = {y = (blockHeight - 2) * TILE_SIZE}
                                    })
                                    gSounds['powerup-reveal']:play()

                                    table.insert(objects, gem)
                                end

                                obj.hit = true
                            end

                            gSounds['empty-block']:play()
                        end
                    }
                )
            end
        end
    end

    local map = TileMap(width, height)
    map.tiles = tiles
    
    return GameLevel(entities, objects, map)
end