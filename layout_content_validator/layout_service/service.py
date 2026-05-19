from layout_service.rules import LAYOUT_RULES

def build_all_layouts(contents):
    """
    Build layout-ready content for hero, carousel, and grid,
    applying layout rules and validating title, media, duration, and size.
    """
    used_ids = set()
    response = {}

    # Sort by priority, view_count, publish_date (newest first)
    sorted_contents = sorted(
        contents,
        key=lambda c: (-c.priority, -c.view_count, -c.publish_date.timestamp())
    )

    def is_valid_for_layout(c, layout):
        rules = LAYOUT_RULES.get(layout, {})

        has_image = bool(c.image_url)
        has_video = bool(c.video_url)
        title = c.title

        # --- Title ---
        if rules.get("require_title") and not title:
            return False

        # --- Media presence ---
        if rules.get("require_image_or_video") and not (has_image or has_video):
            return False

        if rules.get("require_thumbnail") and not has_image:
            return False

        # --- Video rules ---
        if has_video:
            max_duration = rules.get("max_video_duration")
            if max_duration is not None and c.duration_seconds is not None:
                if c.duration_seconds > max_duration:
                    return False

        # --- Image rules ---
        if has_image:
            max_size = rules.get("max_image_size")
            if max_size is not None and c.size_kb is not None:
                if c.size_kb > max_size:
                    return False

        return True

    def allocate_layout(layout_name):
        rules = LAYOUT_RULES[layout_name]
        candidates = [
            c for c in sorted_contents
            if c.id not in used_ids and is_valid_for_layout(c, layout_name)
        ]

        # Enforce grid_multiple for grid only
        if layout_name == "grid":
            multiple = rules.get("grid_multiple", 1)
            remainder = len(candidates) % multiple
            if remainder:
                candidates = candidates[:-remainder]

        # Select items according to min/max
        if len(candidates) >= rules["min_items"]:
            items = candidates[:rules["max_items"]]
            used_ids.update(c.id for c in items)
            return items
        return []

    # Allocate each layout
    response["hero"] = {"layout": "hero", "items": allocate_layout("hero")}
    response["carousel"] = {"layout": "carousel", "items": allocate_layout("carousel")}
    response["grid"] = {"layout": "grid", "items": allocate_layout("grid")}

    return response
