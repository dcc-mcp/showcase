extends SceneTree

const JOINTS := {
    "classic": ["body", "paw.L", "paw.R", "crown"],
    "fold": ["body", "paw.L", "paw.R", "tab.L"],
    "chick": ["body", "head", "wing.L", "wing.R", "headset.R", "headset.L"],
    "crane": ["body", "wing.L", "wing.R"],
}


func _initialize() -> void:
    call_deferred("verify")


func verify() -> void:
    var scene := preload("res://main.tscn").instantiate()
    if scene.chick_build != "standard":
        fail_test("Standard Xiao C must be the default")
        return
    var fit := OS.get_cmdline_user_args().has("--fit")
    if fit:
        scene.chick_build = "fit"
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
        var playing := mixer.current_animation
        var clip := mixer.get_animation(playing)
        if clip.loop_mode != Animation.LOOP_LINEAR:
            fail_test(key + " missing linear loop")
            return
        # Inspect the authored endpoint without wrapping to the first sample.
        clip.loop_mode = Animation.LOOP_NONE
        if key == "chick":
            # Bind-pose mesh widths include the wings. Both cuts share the same rig.
            var expected_width := 1.440024 if fit else 1.538626
            if absf(mesh.mesh.get_aabb().size.x - expected_width) >= 0.0001:
                fail_test("Wrong Xiao C mesh for " + scene.chick_build)
                return
            for ear in ["headset.R", "headset.L"]:
                var index := rig.find_bone(ear)
                if index < 0 or rig.get_bone_parent(index) != rig.find_bone("head"):
                    fail_test("Ear is not parented to the head")
                    return
            # Validate both parent chains and paired motion across the full clip.
            for sample in range(49):
                mixer.seek(float(sample) / 24.0, true)
                var a := rig.get_bone_global_pose(rig.find_bone("headset.R"))
                var b := rig.get_bone_global_pose(rig.find_bone("headset.L"))
                var h := rig.get_bone_global_pose(rig.find_bone("head")).affine_inverse()
                var ra := h * a.origin
                var rb := h * b.origin
                if not Vector3(-ra.x, ra.y, ra.z).is_equal_approx(rb):
                    fail_test("Headset lost symmetry at sample " + str(sample))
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
        report[key].clip = playing
        report[key].seconds = clip.length
    print("VOXY_FIT_OK " if fit else "VOXY_OK ", JSON.stringify(report))
    quit(0)


func fail_test(reason: String) -> void:
    push_error(reason)
    quit(1)
