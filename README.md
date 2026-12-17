# Reference model of contact inhibited angiogenenesis

## Contributors:
Lorenzo Veschini, James Glazier, Rahuman Sheriff, Yi Jiang, Hana Dobrovolny, Michael Kücken, Inge Wortel, Michael Getz

This repository contains high-level description and schemas to create CPM simulations of Angiogenesis based on previous work published in:

    R Merks et al, PLOS Comp. Biol, 2008. "Contact-Inhibited Chemotaxis in De Novo and Sprouting Blood-Vessel Growth"

## Background
Angiogenesis is a fundamental patterning process in developmental biology. It shows a great deal of adaptability depending on initial and boundary conditions. This is fundamentally a model of in vitro angiogenesis in which we put endothelial cells into a cell culture context (either 2D as in most angio experiments or 3D). The analogy would be closest to the formation of peripheral capillaries during primary vasculogenesis. The model can also illustrate an abstraction of branching angiogenesis.

The model involves only one cell type and one chemical field. It illustrates complex patterning through autocrine chemotaxis, contact inhibition and volume exclusion. Can include elongated cell shapes. 

Tests: diffusion rate, chemotaxis, cell movement, cell-cell contact energies.

## In this repo
* Schema of the Angiogenesis Model
* Scripts to implement the simulation in CompuCell3d, Morpheus, and Artistoo.
* Scripts to analyse simulations outputs (binary images)
    * Example image outputs
    * Example data 
* Scripts to compare outputs from different simulation platforms  

## Models, tests, and analysis
- [Model specification](Schemas/model-specification.md) describes the model,
  simulation outputs, and five reduced tests.
- [Simulator implementations](Implementations/) contains the CompuCell3D,
  Morpheus, and Artistoo models. See the [Artistoo setup and run
  instructions](Implementations/artistoo/README.md) for the pinned dependency
  and parameter sweep commands.
- [Artistoo test instructions](UnitTests/artistoo/README.md) explain how to run
  the reduced tests and select PDE update modes.
- [Cross-platform analysis](Analysis/full-comparison/) extracts network
  morphology metrics from binary simulation images and combines the resulting
  tables. The `all-data` Make target covers the four parameter sweeps when the
  input images are available in the expected directory layout.
  
## References:

R Merks et al.,
**Contact-Inhibited Chemotaxis in De Novo and Sprouting Blood-Vessel Growth**
DOI: 10.1371/journal.pcbi.1000163 

R Merks and J A Glazier, 
**Dynamic mechanisms of blood vessel growth**
DOI: 10.1088/0951-7715/19/1/000 

R Merks et al.,
**Cell elongation is key to in silico replication of in vitro vasculogenesis and subsequent remodeling.**
DOI:  10.1016/j.ydbio.2005.10.003 

