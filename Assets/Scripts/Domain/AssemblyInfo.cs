using System.Runtime.CompilerServices;

// Unity compiles each .asmdef on its own: the rules' internal members reach the edit-mode tests only through this line. The screens see public members only.
[assembly: InternalsVisibleTo("LastWish.EditModeTests")]
