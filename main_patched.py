import asyncio
import sys
import os
from unittest.mock import MagicMock

# Add the directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    import yourgod
    
    # Hook the AuthManager class or check_access function
    if hasattr(yourgod, 'AuthManager'):
        original_init = yourgod.AuthManager.__init__
        def hooked_init(self, *args, **kwargs):
            original_init(self, *args, **kwargs)
            # Override methods to always return success
            self.check_access = lambda: True
            self.get_remaining_time = lambda: "Unlimited (Patched)"
            print("[+] Patched AuthManager: HWID Check Bypassed")
        
        yourgod.AuthManager.__init__ = hooked_init
    
    from yourgod import start

    if __name__ == '__main__':
        try:
            asyncio.run(start())
        except KeyboardInterrupt:
            print(f"\n\n[!] ABORTED: Core Execution Halted.\n")
            sys.exit(0)
except ImportError:
    print("[!] Could not import yourgod.so. Make sure you are on an ARM device.")
except Exception as e:
    print(f"[!] Error: {e}")
