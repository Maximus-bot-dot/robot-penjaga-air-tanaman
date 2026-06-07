basic.show_icon(IconNames.HAPPY)

def on_forever():
    if input.pin_is_pressed(TouchPin.P0):
        basic.show_icon(IconNames.YES)
    else:
        basic.show_icon(IconNames.NO)
        music.play(music.tone_playable(262, music.beat(BeatFraction.DOUBLE)),
            music.PlaybackMode.UNTIL_DONE)
        servos.P0.set_angle(180)
        basic.pause(1000)
        servos.P0.set_angle(0)
        basic.pause(1000)
basic.forever(on_forever)
