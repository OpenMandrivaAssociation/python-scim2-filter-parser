Name:		python-scim2-filter-parser
Version:	0.7.0
Release:	1
Summary:	Parser and transpiler for SCIM 2.0 filters
License:	MIT
Group:		Development/Python
URL:		https://pypi.org/project/scim2-filter-parser/
Source0:	scim2_filter_parser-0.7.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(poetry-core)

%description
Parser and transpiler for SCIM 2.0 filters.

%prep
%setup -q -n scim2_filter_parser-0.7.0
sed -i 's/poetry\.masonry\.api/poetry.core.masonry.api/' pyproject.toml

%files
%license LICENSE.txt
%doc README.rst
%{python_sitelib}/scim2_filter_parser
%{python_sitelib}/scim2_filter_parser-0.7.0.dist-info
%{_bindir}/sfp-lexer
%{_bindir}/sfp-parser
%{_bindir}/sfp-query
%{_bindir}/sfp-transpiler
