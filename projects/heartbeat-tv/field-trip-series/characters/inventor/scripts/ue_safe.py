# Wrapper: run the script named in INV_SCRIPT; on any Python error log it and close the editor (ExecCmds would leave it open).
# The Movie Render Queue child process inherits -ExecCmds, so it must do nothing there.
import os, traceback, unreal
if "MRQInstance" not in unreal.SystemLibrary.get_command_line():
    try:
        exec(compile(open(os.environ["INV_SCRIPT"]).read(), os.environ["INV_SCRIPT"], "exec"), {"__name__": "__main__"})
    except SystemExit: pass
    except Exception:
        unreal.log_error("INVSAFE | " + traceback.format_exc().replace("\n", " || ")); unreal.SystemLibrary.quit_editor()
