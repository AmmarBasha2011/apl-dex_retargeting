"""مولّد تلقائياً — مكتبة dex_retargeting لـ APL.

مكتبة dex_retargeting للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dex_retargeting، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEX_RETARGETING_FUNCS = {
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج": "dex_retargeting.seq_retarget.SeqRetargeting",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_جلب_قبوس": "dex_retargeting.seq_retarget.SeqRetargeting.get_qpos",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_ريتارجيت": "dex_retargeting.seq_retarget.SeqRetargeting.retarget",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_ريسيت": "dex_retargeting.seq_retarget.SeqRetargeting.reset",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_ضبط_قبوس": "dex_retargeting.seq_retarget.SeqRetargeting.set_qpos",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_فيربوس": "dex_retargeting.seq_retarget.SeqRetargeting.verbose",
    "ديكس_ريتارجيتينج_تسلسل_ريتارجيت_تسلسل_ريتارجيتينج_وارم_بدء": "dex_retargeting.seq_retarget.SeqRetargeting.warm_start",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف": "dex_retargeting.robot_wrapper.RobotWrapper",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_جلب_جوينت_بارينت_تشيلد_فراميس": "dex_retargeting.robot_wrapper.RobotWrapper.get_joint_parent_child_frames",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_جلب_جوينت_فهرس": "dex_retargeting.robot_wrapper.RobotWrapper.get_joint_index",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_جلب_لينك_بوس": "dex_retargeting.robot_wrapper.RobotWrapper.get_link_pose",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_جلب_لينك_بوس_ينف": "dex_retargeting.robot_wrapper.RobotWrapper.get_link_pose_inv",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_جلب_لينك_فهرس": "dex_retargeting.robot_wrapper.RobotWrapper.get_link_index",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_كومبوت_سينجل_لينك_لوكال_جاكوبيان": "dex_retargeting.robot_wrapper.RobotWrapper.compute_single_link_local_jacobian",
    "ديكس_ريتارجيتينج_روبوت_غلاف_روبوت_غلاف_كومبوت_فوروارد_كينيماتيكس": "dex_retargeting.robot_wrapper.RobotWrapper.compute_forward_kinematics",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_بارس_ميميك_جوينت": "dex_retargeting.retargeting_config.parse_mimic_joint",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_جلب_ريتارجيتينج_إعداد": "dex_retargeting.retargeting_config.get_retargeting_config",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_ريتارجيتينج_إعداد": "dex_retargeting.retargeting_config.RetargetingConfig",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_ريتارجيتينج_إعداد_بويلد": "dex_retargeting.retargeting_config.RetargetingConfig.build",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_ريتارجيتينج_إعداد_حمّل_فروم_ملف": "dex_retargeting.retargeting_config.RetargetingConfig.load_from_file",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_ريتارجيتينج_إعداد_ضبط_افتراضي_وردف_دير": "dex_retargeting.retargeting_config.RetargetingConfig.set_default_urdf_dir",
    "ديكس_ريتارجيتينج_ريتارجيتينج_إعداد_ريتارجيتينج_إعداد_فروم_قاموس": "dex_retargeting.retargeting_config.RetargetingConfig.from_dict",
    "ديكس_ريتارجيتينج_كونستانتس_جلب_افتراضي_إعداد_مسار": "dex_retargeting.constants.get_default_config_path",
    "ديكس_ريتارجيتينج_كونستانتس_روبوت_اسم": "dex_retargeting.constants.RobotName",
    "ديكس_ريتارجيتينج_كونستانتس_ريتارجيتينج_نوع": "dex_retargeting.constants.RetargetingType",
    "ديكس_ريتارجيتينج_كونستانتس_هاند_نوع": "dex_retargeting.constants.HandType",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_كينيماتيك_ادابتور": "dex_retargeting.kinematics_adaptor.KinematicAdaptor",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_كينيماتيك_ادابتور_باكوارد_جاكوبيان": "dex_retargeting.kinematics_adaptor.KinematicAdaptor.backward_jacobian",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_كينيماتيك_ادابتور_فوروارد_قبوس": "dex_retargeting.kinematics_adaptor.KinematicAdaptor.forward_qpos",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_ميميك_جوينت_كينيماتيك_ادابتور": "dex_retargeting.kinematics_adaptor.MimicJointKinematicAdaptor",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_ميميك_جوينت_كينيماتيك_ادابتور_باكوارد_جاكوبيان": "dex_retargeting.kinematics_adaptor.MimicJointKinematicAdaptor.backward_jacobian",
    "ديكس_ريتارجيتينج_كينيماتيكس_ادابتور_ميميك_جوينت_كينيماتيك_ادابتور_فوروارد_قبوس": "dex_retargeting.kinematics_adaptor.MimicJointKinematicAdaptor.forward_qpos",
    "ديكس_ريتارجيتينج_وبتيميزير_بوسيتيون_وبتيميزير": "dex_retargeting.optimizer.PositionOptimizer",
    "ديكس_ريتارجيتينج_وبتيميزير_بوسيتيون_وبتيميزير_جلب_وبجيكتيف_فونكتيون": "dex_retargeting.optimizer.PositionOptimizer.get_objective_function",
    "ديكس_ريتارجيتينج_وبتيميزير_ديكس_بيلوت_وبتيميزير": "dex_retargeting.optimizer.DexPilotOptimizer",
    "ديكس_ريتارجيتينج_وبتيميزير_ديكس_بيلوت_وبتيميزير_جلب_وبجيكتيف_فونكتيون": "dex_retargeting.optimizer.DexPilotOptimizer.get_objective_function",
    "ديكس_ريتارجيتينج_وبتيميزير_ديكس_بيلوت_وبتيميزير_جينيرات_لينك_ينديسيس": "dex_retargeting.optimizer.DexPilotOptimizer.generate_link_indices",
    "ديكس_ريتارجيتينج_وبتيميزير_ديكس_بيلوت_وبتيميزير_ضبط_ديكسبيلوت_ذاكرة_مؤقتة": "dex_retargeting.optimizer.DexPilotOptimizer.set_dexpilot_cache",
    "ديكس_ريتارجيتينج_وبتيميزير_فيكتور_وبتيميزير": "dex_retargeting.optimizer.VectorOptimizer",
    "ديكس_ريتارجيتينج_وبتيميزير_فيكتور_وبتيميزير_جلب_وبجيكتيف_فونكتيون": "dex_retargeting.optimizer.VectorOptimizer.get_objective_function",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير": "dex_retargeting.optimizer.Optimizer",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير_جلب_لينك_ينديسيس": "dex_retargeting.optimizer.Optimizer.get_link_indices",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير_جلب_وبجيكتيف_فونكتيون": "dex_retargeting.optimizer.Optimizer.get_objective_function",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير_ريتارجيت": "dex_retargeting.optimizer.Optimizer.retarget",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير_ضبط_جوينت_حد": "dex_retargeting.optimizer.Optimizer.set_joint_limit",
    "ديكس_ريتارجيتينج_وبتيميزير_وبتيميزير_ضبط_كينيماتيك_ادابتور": "dex_retargeting.optimizer.Optimizer.set_kinematic_adaptor",
    "ديكس_ريتارجيتينج_وبتيميزير_وتيلس_LP_صفّي": "dex_retargeting.optimizer_utils.LPFilter",
    "ديكس_ريتارجيتينج_وبتيميزير_وتيلس_LP_صفّي_التالي": "dex_retargeting.optimizer_utils.LPFilter.next",
    "ديكس_ريتارجيتينج_وبتيميزير_وتيلس_LP_صفّي_ريسيت": "dex_retargeting.optimizer_utils.LPFilter.reset",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF": "dex_retargeting.yourdfpy.URDF",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_اتريبوت_قيمة_خطأ": "dex_retargeting.yourdfpy.URDFAttributeValueError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_اكتب_كسمل": "dex_retargeting.yourdfpy.URDF.write_xml",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_اكتب_كسمل_ملف": "dex_retargeting.yourdfpy.URDF.write_xml_file",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_اكتب_كسمل_نص": "dex_retargeting.yourdfpy.URDF.write_xml_string",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_امسح_يرورس": "dex_retargeting.yourdfpy.URDF.clear_errors",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_بروكين_ريف_خطأ": "dex_retargeting.yourdfpy.URDFBrokenRefError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_بويلد_تري": "dex_retargeting.yourdfpy.URDF.build_tree",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_جلب_لينك_جلوبال_ترانسفورم": "dex_retargeting.yourdfpy.URDF.get_link_global_transform",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_حدّث_كينيماتيكس": "dex_retargeting.yourdfpy.URDF.update_kinematics",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_حمّل": "dex_retargeting.yourdfpy.URDF.load",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_خطأ": "dex_retargeting.yourdfpy.URDFError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_ساف_فاليداتيون_خطأ": "dex_retargeting.yourdfpy.URDFSaveValidationError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_شو": "dex_retargeting.yourdfpy.URDF.show",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_فاليدات": "dex_retargeting.yourdfpy.URDF.validate",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_فاليدات_فيليناميس": "dex_retargeting.yourdfpy.URDF.validate_filenames",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_مالفورميد_خطأ": "dex_retargeting.yourdfpy.URDFMalformedError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_ونسوبورتيد_خطأ": "dex_retargeting.yourdfpy.URDFUnsupportedError",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_يحتوي": "dex_retargeting.yourdfpy.URDF.contains",
    "ديكس_ريتارجيتينج_ياوردفبي_URDF_ينكومبليت_خطأ": "dex_retargeting.yourdfpy.URDFIncompleteError",
    "ديكس_ريتارجيتينج_ياوردفبي_اكتواتور": "dex_retargeting.yourdfpy.Actuator",
    "ديكس_ريتارجيتينج_ياوردفبي_بوكس": "dex_retargeting.yourdfpy.Box",
    "ديكس_ريتارجيتينج_ياوردفبي_ترانسميسيون": "dex_retargeting.yourdfpy.Transmission",
    "ديكس_ريتارجيتينج_ياوردفبي_ترانسميسيون_جوينت": "dex_retargeting.yourdfpy.TransmissionJoint",
    "ديكس_ريتارجيتينج_ياوردفبي_تيكستور": "dex_retargeting.yourdfpy.Texture",
    "ديكس_ريتارجيتينج_ياوردفبي_جوينت": "dex_retargeting.yourdfpy.Joint",
    "ديكس_ريتارجيتينج_ياوردفبي_جيوميتري": "dex_retargeting.yourdfpy.Geometry",
    "ديكس_ريتارجيتينج_ياوردفبي_حد": "dex_retargeting.yourdfpy.Limit",
    "ديكس_ريتارجيتينج_ياوردفبي_ديناميكس": "dex_retargeting.yourdfpy.Dynamics",
    "ديكس_ريتارجيتينج_ياوردفبي_روبوت": "dex_retargeting.yourdfpy.Robot",
    "ديكس_ريتارجيتينج_ياوردفبي_سافيتي_كونترولير": "dex_retargeting.yourdfpy.SafetyController",
    "ديكس_ريتارجيتينج_ياوردفبي_سفير": "dex_retargeting.yourdfpy.Sphere",
    "ديكس_ريتارجيتينج_ياوردفبي_سيليندير": "dex_retargeting.yourdfpy.Cylinder",
    "ديكس_ريتارجيتينج_ياوردفبي_فاليداتيون_هاندلير_صارم": "dex_retargeting.yourdfpy.validation_handler_strict",
    "ديكس_ريتارجيتينج_ياوردفبي_فيسوال": "dex_retargeting.yourdfpy.Visual",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_أضف_بريفيكس": "dex_retargeting.yourdfpy.filename_handler_add_prefix",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ابسولوت_2_ريلاتيف": "dex_retargeting.yourdfpy.filename_handler_absolute2relative",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ريلاتيف": "dex_retargeting.yourdfpy.filename_handler_relative",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ريلاتيف_إلى_وردف_ملف": "dex_retargeting.yourdfpy.filename_handler_relative_to_urdf_file",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ريلاتيف_إلى_وردف_ملف_ريكورسيف": "dex_retargeting.yourdfpy.filename_handler_relative_to_urdf_file_recursive",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ماجيك": "dex_retargeting.yourdfpy.filename_handler_magic",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_ميتا": "dex_retargeting.yourdfpy.filename_handler_meta",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_نول": "dex_retargeting.yourdfpy.filename_handler_null",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_يجنور_ديريكتيف": "dex_retargeting.yourdfpy.filename_handler_ignore_directive",
    "ديكس_ريتارجيتينج_ياوردفبي_فيلينام_هاندلير_يجنور_ديريكتيف_باكاج": "dex_retargeting.yourdfpy.filename_handler_ignore_directive_package",
    "ديكس_ريتارجيتينج_ياوردفبي_كاليبراتيون": "dex_retargeting.yourdfpy.Calibration",
    "ديكس_ريتارجيتينج_ياوردفبي_كولور": "dex_retargeting.yourdfpy.Color",
    "ديكس_ريتارجيتينج_ياوردفبي_كوليسيون": "dex_retargeting.yourdfpy.Collision",
    "ديكس_ريتارجيتينج_ياوردفبي_لينك": "dex_retargeting.yourdfpy.Link",
    "ديكس_ريتارجيتينج_ياوردفبي_ماتيريال": "dex_retargeting.yourdfpy.Material",
    "ديكس_ريتارجيتينج_ياوردفبي_ميش": "dex_retargeting.yourdfpy.Mesh",
    "ديكس_ريتارجيتينج_ياوردفبي_ميميك": "dex_retargeting.yourdfpy.Mimic",
    "ديكس_ريتارجيتينج_ياوردفبي_ينيرتيال": "dex_retargeting.yourdfpy.Inertial",
}

DEX_RETARGETING_CONSTS = {
}

IMPORT_MODULES = ['dex_retargeting', 'dex_retargeting.constants', 'dex_retargeting.kinematics_adaptor', 'dex_retargeting.optimizer', 'dex_retargeting.optimizer_utils', 'dex_retargeting.retargeting_config', 'dex_retargeting.robot_wrapper', 'dex_retargeting.seq_retarget', 'dex_retargeting.yourdfpy']
IMPORT_CHECK = r"(?<![\w.])(?:dex_retargeting)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEX_RETARGETING_HELP = [
    "# dex_retargeting - مكتبة dex_retargeting للغة APL",
]

_DEX_RETARGETING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dex_retargeting_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEX_RETARGETING_CONSTS:
        return DEX_RETARGETING_CONSTS[word]
    if word in DEX_RETARGETING_FUNCS:
        return DEX_RETARGETING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEX_RETARGETING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEX_RETARGETING_TOKEN.sub(_dex_retargeting_replace, text)
