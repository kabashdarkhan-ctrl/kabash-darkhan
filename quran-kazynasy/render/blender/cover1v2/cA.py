for i,a in enumerate(ac):
    a.at(t,yaw=(.30,0,-.30)[i],pit=-.06,roll=(.10,0,-.10)[i],bl=1,op=(.85,.7,.9)[i],smile=.25,mw=.5,big=(1.08,1.04,1.08)[i],R='chest' if i!=1 else 'raise',L='lap')
cy.samples=cy.samples
camera((0,-3.2,1.14),(0,.3,1.14),43,4,(0,.2,.8))
