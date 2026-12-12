extends SceneTree

const JOINTS := {
    "classic": ["body", "paw.L", "paw.R", "crown"],
    "fold": ["body", "paw.L", "paw.R", "tab.L"],
    "chick": ["body", "head", "wing.L", "wing.R", "headset.R"],
    "crane": ["body", "wing.L", "wing.R"],
}


func _initialize() -> void:
    call_deferred("verify")


func verify() -> void:
    var scene := preload("res://main.tscn").instantiate()
    root.add_child(scene)
    await process_frame
    if root.get_camera_3d() == null or scene.get_node_or_null("theatre") == null:
        fail_test("Missing stage or camera")
        return
    var report := {}
    for key in scene.PLACES:
        var actor: Node3D = scene.get_node(key)
        var meshes := actor.find_children("*", "MeshInstance3D", true, false)
        if meshes.size() != 1:
            fail_test(key + " expected one mesh")
            return
        var mesh := meshes[0] as MeshInstance3D
        var surfaces := mesh.mesh.get_surface_count()
        var triangles := mesh.mesh.get_faces().size() / 3
        if surfaces < 3 or triangles == 0:
            fail_test(key + " empty mesh or missing surfaces")
            return
        for i in surfaces:
            if not mesh.get_active_material(i) is StandardMaterial3D:
                fail_test(key + " missing material")
                return
        report[key] = {"materials": surfaces, "triangles": triangles, "bounds_m": [
            mesh.mesh.get_aabb().size.x, mesh.mesh.get_aabb().size.y, mesh.mesh.get_aabb().size.z]}
        if key == "theatre":
            continue
        var rigs := actor.find_children("*", "Skeleton3D", true, false)
        var players := actor.find_children("*", "AnimationPlayer", true, false)
        if rigs.size() != 1 or players.size() != 1 or not mesh.skin:
            fail_test(key + " missing skin, rig or clip")
            return
        var rig := rigs[0] as Skeleton3D
        var mixer := players[0] as AnimationPlayer
        if not mixer.is_playing() or not is_equal_approx(mixer.current_animation_length, 2.0):
            fail_test(key + " playback")
            return
        var joints: Array[String] = []
        for index in rig.get_bone_count():
            var joint := rig.get_bone_name(index)
            joints.append(joint)
            mixer.seek(0.0, true)
            var rest := rig.get_bone_pose(index)
            mixer.seek(0.375, true)
            if rig.get_bone_pose(index).is_equal_approx(rest):
                fail_test(key + " static joint " + joint)
                return
            mixer.seek(2.0, true)
            if not rig.get_bone_pose(index).is_equal_approx(rest):
                fail_test(key + " loop seam " + joint)
                return
        if joints.size() != JOINTS[key].size() or not joints.all(func(j): return j in JOINTS[key]):
            fail_test(key + " unexpected joints " + str(joints))
            return
        report[key].joints = joints
        report[key].clip = mixer.current_animation
        report[key].seconds = mixer.current_animation_length
    print("VOXY_OK ", JSON.stringify(report))
    quit(0)


func fail_test(reason: String) -> void:
    push_error(reason)
    quit(1)
