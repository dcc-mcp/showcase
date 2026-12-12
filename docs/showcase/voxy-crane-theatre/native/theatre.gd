extends Node3D

# Blender (x,y,z) becomes Godot (x,z,-y). Cast GLBs stay origin-centred.
# Both body cuts use the same actor, joint names and placement.
@export_enum("standard", "fit") var chick_build: String = "standard"

const PLACES := {
    "theatre": [Vector3.ZERO, 0.0],
    "classic": [Vector3(-1.939, 0.088, -0.015), 0.31],
    "fold": [Vector3(1.939, 0.088, -0.015), -0.27],
    "chick": [Vector3(0, 0.088, 0.396), 0.18],
    "crane": [Vector3(0, 2.23, -0.025), -0.24],
}


func _ready() -> void:
    for key in PLACES:
        if not place(key):
            push_error("Could not load " + key)
            get_tree().quit(1)
            return
    var camera := Camera3D.new()
    add_child(camera)
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.keep_aspect = Camera3D.KEEP_WIDTH
    camera.size = 7.137
    camera.position = Vector3(0, 4.057, 12)
    camera.look_at(Vector3(0, 1.411, 0))
    camera.current = true
    var environment := Environment.new()
    environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    environment.ambient_light_color = Color("fff2df")
    environment.ambient_light_energy = 0.48
    camera.environment = environment
    illuminate(Vector3(-3, 6, 4.4), Color("ffecd4"), 1.22, true)
    illuminate(Vector3(4, 3.7, 2.4), Color("c9e6ff"), 0.53, false)
    illuminate(Vector3(0.5, 4, -1.4), Color("ffcf96"), 0.86, false)


func place(key: String) -> bool:
    # Source-only runs work without an editor cache. Exported projects use PackedScene.
    var asset := "chick-fit" if key == "chick" and chick_build == "fit" else key
    var path := "res://cast/%s.glb" % asset
    var actor: Node3D
    if ResourceLoader.exists(path, "PackedScene"):
        actor = load(path).instantiate()
    else:
        var doc := GLTFDocument.new()
        var state := GLTFState.new()
        if doc.append_from_file(path, state) != OK:
            return false
        actor = doc.generate_scene(state) as Node3D
    if actor == null:
        return false
    actor.name = key
    add_child(actor)
    actor.position = PLACES[key][0]
    actor.rotation.y = PLACES[key][1]
    if key == "theatre":
        return true
    var players := actor.find_children("*", "AnimationPlayer", true, false)
    if players.size() != 1:
        return false
    var mixer := players[0] as AnimationPlayer
    for clip in mixer.get_animation_list():
        if clip != "RESET":
            mixer.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
            mixer.play(clip)
            return true
    return false


func illuminate(pos: Vector3, tint: Color, energy: float, shadows: bool) -> void:
    var lamp := DirectionalLight3D.new()
    add_child(lamp)
    lamp.position = pos
    lamp.look_at(Vector3(0, 0.86, 0))
    lamp.light_color = tint
    lamp.light_energy = energy
    lamp.shadow_enabled = shadows
