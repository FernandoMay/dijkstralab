# Lab Report Directory

This directory contains the complete LaTeX lab report for the Dijkstra's Algorithm implementation.

## Files

### lab_report.tex
The main LaTeX document containing:
- Title page with group information
- Table of contents
- Complete lab report sections
- Theoretical background
- Implementation details
- Results and analysis
- Conclusions and references
- Appendices

### figures/
Directory for report figures and diagrams (currently empty, but can be used for network topology diagrams, flowcharts, etc.)

## Compilation

### Required LaTeX Packages
- `amsmath, amssymb, amsfonts` - Mathematical notation
- `graphicx` - Image inclusion
- `algorithm, algorithmic` - Algorithm pseudocode
- `booktabs` - Professional tables
- `listings` - Code syntax highlighting
- `hyperref` - PDF links and bookmarks
- `geometry` - Page layout
- `fancyhdr` - Headers and footers

### Compilation Commands
```bash
# Basic compilation
pdflatex lab_report.tex

# Full compilation with bibliography and cross-references
pdflatex lab_report.tex
pdflatex lab_report.tex
pdflatex lab_report.tex

# Using latexmk for automated compilation
latexmk -pdf lab_report.tex

# Clean auxiliary files
latexmk -c
```

## Report Structure

### Main Sections
1. **Introduction** - Background, objectives, and requirements
2. **Theoretical Background** - Graph theory and algorithm description
3. **Implementation Details** - Language-specific implementations
4. **Experimental Setup** - Test environment and network topology
5. **Results and Analysis** - Output tables and performance comparison
6. **Discussion** - Strengths, limitations, and applications
7. **Conclusion** - Summary and future work
8. **References** - Academic sources
9. **Appendix** - Additional resources

### Key Features
- **Professional Formatting**: Academic paper style with proper citations
- **Code Listings**: Syntax-highlighted code for all three languages
- **Mathematical Notation**: Proper algorithm description and analysis
- **Tables and Figures**: Well-formatted results and network topology
- **Cross-References**: Automatic numbering and referencing
- **Bibliography**: Academic references in proper format

## Customization

### Updating Group Information
Edit the title section in `lab_report.tex`:
```latex
\author{Group Members: Your Name \quad Student ID: YourID\\
\vspace{0.3cm}
Partner Name \quad Student ID: PartnerID}
\date{Date: \today}
```

### Adding Figures
Place image files in the `figures/` directory and include them:
```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=0.8\textwidth]{figures/network_topology.png}
    \caption{Network Topology Diagram}
    \label{fig:topology}
\end{figure}
```

### Modifying Code Listings
Update the code listings to reflect your actual implementation:
```latex
\begin{lstlisting}[style=cppstyle, caption=Your Function]
// Your C++ code here
\end{lstlisting}
```

## Output

The compiled PDF will include:
- Professional academic formatting
- Automatic page numbering
- Table of contents with clickable links
- Properly formatted code listings
- Mathematical equations and algorithms
- Bibliography and references
- Appendix with additional materials

## Tips for Compilation

1. **Install Required Packages**: Make sure all LaTeX packages are installed
2. **Run Multiple Times**: Compile at least twice for proper cross-references
3. **Check for Errors**: Look for compilation errors in the log file
4. **Use latexmk**: Automates the compilation process
5. **Clean Regularly**: Remove auxiliary files to avoid conflicts

## Troubleshooting

### Common Issues
- **Missing Packages**: Install missing TeX packages using your package manager
- **Compilation Errors**: Check syntax in LaTeX commands and code listings
- **Font Issues**: Ensure proper fonts are installed for special characters
- **Image Problems**: Verify image formats and paths are correct

### Getting Help
- Consult your LaTeX documentation
- Check online LaTeX forums and resources
- Use LaTeX editors with built-in error checking
- Test compilation in smaller sections if needed