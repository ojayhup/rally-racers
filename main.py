def on_life_zero():
    if carnival.get_timer_value() >= 10:
        game.set_game_over_message(True, "NICE ONE")
        game.game_over(True)
    else:
        game.set_game_over_message(False, "SORRY TRY AGAIN")
        game.game_over(False)
        game.reset()
info.on_life_zero(on_life_zero)

def on_on_overlap(sprite, otherSprite):
    sprites.destroy(otherSprite)
    info.change_life_by(-1)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap)

car_3: Sprite = None
car_2: Sprite = None
scene.set_background_image(assets.image("""
    road
    """))
car_1 = sprites.create(assets.image("""
    car play
    """), SpriteKind.player)
scroller.scroll_background_with_speed(-50, 0)
controller.move_sprite(car_1)
controller.move_sprite(car_1)
animation.run_image_animation(car_1,
    [img("""
            . . . . e e e e e . . . . . . .
            . . . e 2 2 2 2 2 e e . . . . .
            . . e 2 2 2 2 2 2 2 e e . . . .
            . e b 4 2 2 2 2 2 4 9 e . . . .
            e b 9 4 2 2 2 2 4 4 9 9 e e . .
            e 9 9 4 2 2 2 4 4 4 9 9 2 2 e .
            e 9 9 2 4 4 4 4 4 2 9 9 2 2 2 e
            e 9 9 e e e e e e e 9 9 2 2 2 e
            e 9 b e b e b b b e b 9 2 2 2 e
            e b e b b e b b b b e e e e 2 e
            e e e 2 2 e 2 2 2 2 e e 3 3 e e
            e e e e e e e e e e e e e 3 3 e
            e e e e e e e e e e e e e e e e
            e e f f f e e e e f f f e e e e
            . f c c b f e e f c c b f e e .
            . . f b b . . . . f b b . . . .
            """),
        img("""
            . . . . e e e e e . . . . . . .
            . . . e 2 2 2 2 2 e e . . . . .
            . . e 2 2 2 2 2 2 2 e e . . . .
            . e b 4 2 2 2 4 4 4 9 e . . . .
            e b 9 4 2 2 4 4 4 4 9 9 e e . .
            e 9 9 4 2 4 4 4 4 4 9 9 2 2 e .
            e 9 9 2 4 4 4 4 4 2 9 9 2 2 2 e
            e 9 9 e e e e e e e 9 9 2 2 2 e
            e 9 b e b e b b b e b 9 2 2 2 e
            e b e b b e b b b b e e e e 2 e
            e e e 2 2 e 2 2 2 2 e e 3 3 e e
            e e e e e e e e e e e e e 3 3 e
            e e e e e e e e e e e e e e e e
            e e f f f e e e e f f f e e e e
            . f b f f f e e f b f f f e e .
            . . b b c . . . . b b c . . . .
            """),
        img("""
            . . . . e e e e e . . . . . . .
            . . . e 2 2 2 2 2 e e . . . . .
            . . e 2 2 2 2 2 2 2 e e . . . .
            . e b 4 4 4 2 2 2 4 9 e . . . .
            e b 9 4 4 4 2 2 2 4 9 9 e e . .
            e 9 9 4 4 2 2 2 4 4 9 9 2 2 e .
            e 9 9 2 4 4 4 4 4 2 9 9 2 2 2 e
            e 9 9 e e e e e e e 9 9 2 2 2 e
            e 9 b e b e b b b e b 9 2 2 2 e
            e b e b b e b b b b e e e e 2 e
            e e e 2 2 e 2 2 2 2 e e 3 3 e e
            e e e e e e e e e e e e e 3 3 e
            e e e e e e e e e e e e e e e e
            e e f f f e e e e f f f e e e e
            . f b b c f e e f b b c f e e .
            . . f f f . . . . f f f . . . .
            """),
        img("""
            . . . . e e e e e . . . . . . .
            . . . e 2 2 2 2 2 e e . . . . .
            . . e 2 2 2 2 2 2 2 e e . . . .
            . e b 4 2 2 2 2 2 4 9 e . . . .
            e b 9 4 2 2 2 2 2 4 9 9 e e . .
            e 9 9 4 2 2 2 2 4 4 9 9 2 2 e .
            e 9 9 2 4 4 4 4 4 2 9 9 2 2 2 e
            e 9 9 e e e e e e e 9 9 2 2 2 e
            e 9 b e b e b b b e b 9 2 2 2 e
            e b e b b e b b b b e e e e 2 e
            e e e 2 2 e 2 2 2 2 e e 3 3 e e
            e e e e e e e e e e e e e 3 3 e
            e e e e e e e e e e e e e e e e
            e e f f f e e e e f f f e e e e
            . f c b b f e e f c b b f e e .
            . . f f c . . . . f f c . . . .
            """)],
    500,
    False)
carnival.start_timer()
info.set_life(10)

def on_forever():
    global car_2, car_3
    car_2 = sprites.create_projectile_from_side(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . 3 3 3 3 3 3 3 3 . .
            . . . . . 3 c 3 3 3 3 3 3 d 3 .
            . . . . 3 c c 3 3 3 3 3 3 d c 3
            . . d 3 d c c 3 d d d d d d c c
            . d 3 3 d c b a a a a a a a 3 c
            . 3 3 3 d b a a b b b a b b a 3
            . 3 3 3 3 3 a b b b b a b b b a
            . 3 3 3 3 a 3 3 3 3 3 a 3 3 3 a
            . 3 d d 3 a f a a a f a a a a a
            . d d 3 a a a f a a f a a a a a
            . a a a a a a a f f f a a a a a
            . a a a a f f f a a a a f f f f
            . . . a f f f f f a a f f f f f
            . . . . f f f f . . . . f f f .
            . . . . . . . . . . . . . . . .
            """),
        -90,
        0)
    car_3 = sprites.create_projectile_from_side(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . 6 6 6 6 6 6 6 6 . .
            . . . . . 6 c 6 6 6 6 6 6 9 6 .
            . . . . 6 c c 6 6 6 6 6 6 9 c 6
            . . d 6 9 c c 6 9 9 9 9 9 9 c c
            . d 6 6 9 c b 8 8 8 8 8 8 8 6 c
            . 6 6 6 9 b 8 8 b b b 8 b b 8 6
            . 6 6 6 6 6 8 b b b b 8 b b b 8
            . 6 6 6 6 8 6 6 6 6 6 8 6 6 6 8
            . 6 d d 6 8 f 8 8 8 f 8 8 8 8 8
            . d d 6 8 8 8 f 8 8 f 8 8 8 8 8
            . 8 8 8 8 8 8 8 f f f 8 8 8 8 8
            . 8 8 8 8 f f f 8 8 8 8 f f f f
            . . . 8 f f f f f 8 8 f f f f f
            . . . . f f f f . . . . f f f .
            . . . . . . . . . . . . . . . .
            """),
        -90,
        0)
    car_2.y = randint(15, 115)
    car_3.y = randint(15, 115)
    car_2.set_kind(SpriteKind.enemy)
    car_3.set_kind(SpriteKind.enemy)
    pause(1000)
    animation.run_image_animation(car_3,
        assets.animation("""
            projectile
            """),
        500,
        True)
forever(on_forever)
