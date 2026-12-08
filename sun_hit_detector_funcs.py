"""مولّد تلقائياً — مكتبة sun_hit_detector لـ APL.

مكتبة sun_hit_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sun_hit_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUN_HIT_DETECTOR_FUNCS = {
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_تيميستامب_نتيجة": "sun_hit_detector.simulator.time_range.TimestampResult",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_حمّل_سون_بيانات_فروم_جسون": "sun_hit_detector.simulator.time_range.load_sun_data_from_json",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_ساف_سيمولاتيون_نتيجة": "sun_hit_detector.simulator.time_range.save_simulation_result",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سون_بيانات_بوينت": "sun_hit_detector.simulator.time_range.SunDataPoint",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سون_بيانات_بوينت_إلى_قاموس": "sun_hit_detector.simulator.time_range.SunDataPoint.to_dict",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سون_بيانات_بوينت_فروم_قاموس": "sun_hit_detector.simulator.time_range.SunDataPoint.from_dict",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سيمولات_وقت_مدى": "sun_hit_detector.simulator.time_range.simulate_time_range",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سيمولاتيون_نتيجة": "sun_hit_detector.simulator.time_range.SimulationResult",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_سيمولاتيون_نتيجة_إلى_قاموس": "sun_hit_detector.simulator.time_range.SimulationResult.to_dict",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_كونسوليدات_إلى_ينتيرفالس": "sun_hit_detector.simulator.time_range.consolidate_to_intervals",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_هيت_ينتيرفال": "sun_hit_detector.simulator.time_range.HitInterval",
    "سون_هيت_ديتيكتور_سيمولاتور_وقت_مدى_هيت_ينتيرفال_إلى_قاموس": "sun_hit_detector.simulator.time_range.HitInterval.to_dict",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_بلانت_سيليندير": "sun_hit_detector.visualization.scene_builder.create_plant_cylinder",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_سون_ريس": "sun_hit_detector.visualization.scene_builder.create_sun_rays",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_سون_ينديكاتور": "sun_hit_detector.visualization.scene_builder.create_sun_indicator",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_عينة_بوينتس_ماركيرس": "sun_hit_detector.visualization.scene_builder.create_sample_points_markers",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_كوردينات_اكسيس": "sun_hit_detector.visualization.scene_builder.create_coordinate_axes",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_نافذة_فرام": "sun_hit_detector.visualization.scene_builder.create_window_frame",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_إنشاء_نافذة_ميش": "sun_hit_detector.visualization.scene_builder.create_window_mesh",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_بويلد_سين": "sun_hit_detector.visualization.scene_builder.build_scene",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_سين_بويلدير_فيسواليز_هيت_تيست": "sun_hit_detector.visualization.scene_builder.visualize_hit_test",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_ينتيراكتيف_إنشاء_وقت_سليدير_فيسواليزاتيون": "sun_hit_detector.visualization.interactive.create_time_slider_visualization",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_ينتيراكتيف_بويلد_ينتيراكتيف_هتمل": "sun_hit_detector.visualization.interactive.build_interactive_html",
    "سون_هيت_ديتيكتور_فيسواليزاتيون_ينتيراكتيف_جينيرات_عينة_سون_بيانات": "sun_hit_detector.visualization.interactive.generate_sample_sun_data",
    "سون_هيت_ديتيكتور_كور_جيوميتري_ازيموث_إلى_ديريكتيون_2_د": "sun_hit_detector.core.geometry.azimuth_to_direction_2d",
    "سون_هيت_ديتيكتور_كور_جيوميتري_انجل_بيتوين_فيكتورس": "sun_hit_detector.core.geometry.angle_between_vectors",
    "سون_هيت_ديتيكتور_كور_جيوميتري_انجليس_فروم_سون_ديريكتيون": "sun_hit_detector.core.geometry.angles_from_sun_direction",
    "سون_هيت_ديتيكتور_كور_جيوميتري_بروجيكت_ونتو_بلان": "sun_hit_detector.core.geometry.project_onto_plane",
    "سون_هيت_ديتيكتور_كور_جيوميتري_دوت": "sun_hit_detector.core.geometry.dot",
    "سون_هيت_ديتيكتور_كور_جيوميتري_سون_ديريكتيون_سيمبليفيد": "sun_hit_detector.core.geometry.sun_direction_simplified",
    "سون_هيت_ديتيكتور_كور_جيوميتري_سون_ديريكتيون_فروم_انجليس": "sun_hit_detector.core.geometry.sun_direction_from_angles",
    "سون_هيت_ديتيكتور_كور_جيوميتري_كروس": "sun_hit_detector.core.geometry.cross",
    "سون_هيت_ديتيكتور_كور_جيوميتري_نورماليز": "sun_hit_detector.core.geometry.normalize",
    "سون_هيت_ديتيكتور_كور_ري_كاستينج_ري_تقاطع": "sun_hit_detector.core.ray_casting.RayIntersection",
    "سون_هيت_ديتيكتور_كور_ري_كاستينج_ري_نافذة_تقاطع": "sun_hit_detector.core.ray_casting.ray_window_intersection",
    "سون_هيت_ديتيكتور_كور_ري_كاستينج_ري_هيتس_أي_نافذة": "sun_hit_detector.core.ray_casting.ray_hits_any_window",
    "سون_هيت_ديتيكتور_كور_ري_كاستينج_ري_ينتيرسيكتس_نافذة": "sun_hit_detector.core.ray_casting.ray_intersects_window",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_جلب_سونريس_سونسيت": "sun_hit_detector.core.sun_position.get_sunrise_sunset",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_جينيرات_سون_بيانات_فور_تاريخ": "sun_hit_detector.core.sun_position.generate_sun_data_for_date",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_ريسولف_تيميزون_وفسيت": "sun_hit_detector.core.sun_position.resolve_timezone_offset",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_سون_بوسيتيون": "sun_hit_detector.core.sun_position.SunPosition",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_كالكولات_سون_بوسيتيون": "sun_hit_detector.core.sun_position.calculate_sun_position",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_لوكاتيون": "sun_hit_detector.core.sun_position.Location",
    "سون_هيت_ديتيكتور_كور_سون_بوسيتيون_لوكاتيون_فروم_إعداد": "sun_hit_detector.core.sun_position.Location.from_config",
    "سون_هيت_ديتيكتور_كور_كورديناتيس_برينت_كوردينات_معلومات": "sun_hit_detector.core.coordinates.print_coordinate_info",
    "سون_هيت_ديتيكتور_كور_كورديناتيس_بلانت_بوسيتيون_فروم_وال_ديستانسيس": "sun_hit_detector.core.coordinates.plant_position_from_wall_distances",
    "سون_هيت_ديتيكتور_كور_كورديناتيس_بوسيتيون_فروم_وال_ديستانسيس": "sun_hit_detector.core.coordinates.position_from_wall_distances",
    "سون_هيت_ديتيكتور_كور_كورديناتيس_وال_ديستانسيس_فروم_بوسيتيون": "sun_hit_detector.core.coordinates.wall_distances_from_position",
    "سون_هيت_ديتيكتور_كور_كورديناتيس_وال_نورمال_إلى_ينوارد_ديريكتيون": "sun_hit_detector.core.coordinates.wall_normal_to_inward_direction",
    "سون_هيت_ديتيكتور_كور_موديلس_إعداد": "sun_hit_detector.core.models.Config",
    "سون_هيت_ديتيكتور_كور_موديلس_إعداد_إلى_قاموس": "sun_hit_detector.core.models.Config.to_dict",
    "سون_هيت_ديتيكتور_كور_موديلس_إعداد_فروم_جسون_ملف": "sun_hit_detector.core.models.Config.from_json_file",
    "سون_هيت_ديتيكتور_كور_موديلس_إعداد_فروم_قاموس": "sun_hit_detector.core.models.Config.from_dict",
    "سون_هيت_ديتيكتور_كور_موديلس_بلانت": "sun_hit_detector.core.models.Plant",
    "سون_هيت_ديتيكتور_كور_موديلس_سيمولاتيون_إعداد": "sun_hit_detector.core.models.SimulationConfig",
    "سون_هيت_ديتيكتور_كور_موديلس_لوكاتيون": "sun_hit_detector.core.models.Location",
    "سون_هيت_ديتيكتور_كور_موديلس_نافذة": "sun_hit_detector.core.models.Window",
    "سون_هيت_ديتيكتور_كور_موديلس_نافذة_جلب_كورنيرس": "sun_hit_detector.core.models.Window.get_corners",
    "سون_هيت_ديتيكتور_كور_موديلس_نافذة_سون_ديتيل": "sun_hit_detector.core.models.WindowSunDetail",
    "سون_هيت_ديتيكتور_كور_موديلس_نافذة_سون_نتيجة": "sun_hit_detector.core.models.WindowSunResult",
    "سون_هيت_ديتيكتور_كور_موديلس_نافذة_سون_نتيجة_إلى_قاموس": "sun_hit_detector.core.models.WindowSunResult.to_dict",
    "سون_هيت_ديتيكتور_كور_موديلس_هيت_نتيجة": "sun_hit_detector.core.models.HitResult",
    "سون_هيت_ديتيكتور_كور_موديلس_وال": "sun_hit_detector.core.models.Wall",
    "سون_هيت_ديتيكتور_كور_نافذة_سون_تشيك_نافذة_سون_يكسبوسور_جيوميتريك": "sun_hit_detector.core.window_sun.check_window_sun_exposure_geometric",
    "سون_هيت_ديتيكتور_كور_نافذة_سون_تشيك_نوافذ_فروم_إعداد": "sun_hit_detector.core.window_sun.check_windows_from_config",
    "سون_هيت_ديتيكتور_كور_نافذة_سون_فاليدات_نافذة_سون_ويث_ري": "sun_hit_detector.core.window_sun.validate_window_sun_with_ray",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_تشيك_بلانت_هيت_بير_نافذة": "sun_hit_detector.core.hit_test.check_plant_hit_per_window",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_تشيك_بلانت_هيت_بير_نافذة_فروم_إعداد": "sun_hit_detector.core.hit_test.check_plant_hit_per_window_from_config",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_تشيك_سون_هيتس_بلانت": "sun_hit_detector.core.hit_test.check_sun_hits_plant",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_تشيك_سون_هيتس_بلانت_فروم_إعداد": "sun_hit_detector.core.hit_test.check_sun_hits_plant_from_config",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_جلب_ديتيليد_هيت_معلومات": "sun_hit_detector.core.hit_test.get_detailed_hit_info",
    "سون_هيت_ديتيكتور_كور_هيت_تيست_جينيرات_بلانت_عينة_بوينتس": "sun_hit_detector.core.hit_test.generate_plant_sample_points",
}

SUN_HIT_DETECTOR_CONSTS = {
}

IMPORT_MODULES = ['sun_hit_detector', 'sun_hit_detector.core.coordinates', 'sun_hit_detector.core.geometry', 'sun_hit_detector.core.hit_test', 'sun_hit_detector.core.models', 'sun_hit_detector.core.ray_casting', 'sun_hit_detector.core.sun_position', 'sun_hit_detector.core.window_sun', 'sun_hit_detector.simulator.time_range', 'sun_hit_detector.visualization.interactive', 'sun_hit_detector.visualization.scene_builder']
IMPORT_CHECK = r"(?<![\w.])(?:sun_hit_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUN_HIT_DETECTOR_HELP = [
    "# sun_hit_detector - مكتبة sun_hit_detector للغة APL",
]

_SUN_HIT_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sun_hit_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUN_HIT_DETECTOR_CONSTS:
        return SUN_HIT_DETECTOR_CONSTS[word]
    if word in SUN_HIT_DETECTOR_FUNCS:
        return SUN_HIT_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUN_HIT_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUN_HIT_DETECTOR_TOKEN.sub(_sun_hit_detector_replace, text)
