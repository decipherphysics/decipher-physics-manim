"""
Helper function for correctly coloring all instances of specific patterns in Tex/TexText objects.

The key insight: For accurate indexing, patterns MUST be in the `isolate` parameter when creating
the Tex object. This function provides a wrapper that creates Tex objects with proper isolation.
"""

import re
from manimlib import *


def create_colored_tex(tex_string, color_map: dict, **tex_kwargs):
    """
    Create a Tex object with patterns properly isolated and colored.
    
    This is the CORRECT way to color Tex objects - by isolating patterns during creation.
    
    Parameters:
    -----------
    tex_string : str
        The LaTeX string
    color_map : dict
        Dictionary mapping patterns to colors. Patterns will be added to isolate list.
        Patterns can be strings or regex patterns.
    **tex_kwargs
        Additional arguments to pass to Tex constructor (font_size, etc.)
    
    Returns:
    --------
    Tex object with all patterns correctly colored
    
    Examples:
    ---------
    >>> eq = create_colored_tex(
    ...     r"V(t) = V_0 (1 - e^{-t/RC})",
    ...     {
    ...         "V(t)": TEAL,
    ...         "V_0": TEAL,
    ...         "t": PURPLE_A,
    ...         "RC": GREEN
    ...     },
    ...     font_size=36
    ... )
    """
    # Extract isolate list from kwargs if present
    isolate = list(tex_kwargs.pop('isolate', []))
    if isinstance(isolate, (str, re.Pattern, tuple)):
        isolate = [isolate]
    
    # Add all patterns from color_map to isolate list
    for pattern in color_map.keys():
        if isinstance(pattern, (str, re.Pattern)):
            if pattern not in isolate:
                isolate.append(pattern)
    
    # Create Tex object with patterns isolated
    tex_obj = Tex(tex_string, isolate=isolate, **tex_kwargs)
    
    # Now color using the color_map
    # Since patterns are isolated, set_color_by_tex will work correctly
    for pattern, color in color_map.items():
        try:
            tex_obj.set_color_by_tex(pattern, color)
        except Exception:
            pass  # Skip if coloring fails
    
    return tex_obj


def color_tex_consistently(mobject, color_map: dict):
    """
    Color all instances of specific patterns in an EXISTING Tex or TexText object.
    
    This function works by:
    1. Finding all string spans that match each pattern
    2. Using the mobject's labelled_spans to map spans to submobject indices
    3. Directly coloring the correct submobjects
    
    This approach is more reliable than set_color_by_tex when patterns aren't isolated.
    
    Parameters:
    -----------
    mobject : Tex or TexText
        The mobject to color
    color_map : dict
        Dictionary mapping patterns to colors. Patterns can be:
        - Strings (will be escaped)
        - Regex patterns (as re.Pattern objects)
    
    Returns:
    --------
    The mobject (modified in place)
    """
    tex_string = mobject.get_string()
    
    # Process each pattern
    for pattern, color in color_map.items():
        # Convert pattern to regex if it's a string
        if isinstance(pattern, str):
            # For simple strings, escape them
            regex_pattern = re.compile(re.escape(pattern))
        elif isinstance(pattern, re.Pattern):
            regex_pattern = pattern
        else:
            continue
        
        # Find all matches in the string
        matches = list(regex_pattern.finditer(tex_string))
        
        if not matches:
            continue
        
        # For each match, find the corresponding submobjects
        for match in matches:
            match_span = match.span()
            match_start, match_end = match_span
            
            # Find submobject indices that correspond to this span
            # Use the mobject's internal method to get indices
            try:
                # Get indices using the span
                indices_list = mobject.get_submob_indices_list_by_span(match_span)
                
                # Color all submobjects in this list
                for idx in indices_list:
                    if 0 <= idx < len(mobject.submobjects):
                        mobject.submobjects[idx].set_color(color)
            except AttributeError:
                # Fallback: try using set_color_by_tex
                try:
                    mobject.set_color_by_tex(pattern, color)
                except:
                    pass
    
    return mobject


def color_tex_by_function(mobject, function_colors: dict, variable_colors: dict = None):
    """
    Convenience function specifically for coloring physics equations with functions and variables.
    
    Parameters:
    -----------
    mobject : Tex or TexText
        The mobject to color
    function_colors : dict
        Dictionary mapping function names to colors.
        Keys should be like "V", "Q", "I", "U" (without parentheses)
        Example: {"V": TEAL, "Q": vibrant_red}
    variable_colors : dict, optional
        Dictionary mapping variable names to colors.
        Example: {"t": PURPLE_A, "RC": GREEN}
    
    Examples:
    ---------
    >>> eq = Tex(r"V(t) = V_0 (1 - e^{-t/RC})")
    >>> color_tex_by_function(eq, 
    ...     function_colors={"V": TEAL, "Q": vibrant_red},
    ...     variable_colors={"t": PURPLE_A, "RC": GREEN}
    ... )
    """
    color_map = {}
    
    # Add function colors (V, Q, I, U)
    for func_name, color in function_colors.items():
        # Color the function name when followed by parenthesis: V(t), Q(t), etc.
        color_map[f"{func_name}("] = color
        # Also color the subscripted version: V_0, Q_0, etc.
        color_map[f"{func_name}_0"] = color
    
    # Add variable colors
    if variable_colors:
        color_map.update(variable_colors)
    
    return color_tex_consistently(mobject, color_map)

