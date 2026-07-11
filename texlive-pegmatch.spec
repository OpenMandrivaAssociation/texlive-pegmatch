%global tl_name pegmatch
%global tl_revision 79121

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2025B
Release:	%{tl_revision}.1
Summary:	Parsing Expression Grammars for TeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/pegmatch
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pegmatch.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pegmatch.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package ports PEG (Parsing Expression Grammars) to TeX. Following
the design in LPeg (Parsing Expression Grammars for Lua), it defines
patterns as LaTeX3 variables, and offers several operators to compose
patterns. In general, PEG matching is much more powerful than RE
(Regular Expressions) matching.

