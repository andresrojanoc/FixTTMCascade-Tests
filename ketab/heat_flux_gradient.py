#copy the output of the debug message here

T = 309.02493437301365
ke_variable = 0.11164379990728114
ke_grid_center = 0.11164379990728114
heat_flux_gradient = -0.0017942295913571668
dxinv = 0.026935765573172985
dyinv = 0.026935765573172985
dzinv = 0.026935765573172985
T_x_minus = 303.6348760322707
T_x_plus = 303.2293687679857
T_y_minus = 306.76844446560705
T_y_plus = 302.0874182987663
T_z_minus = 307.77907192355457
T_z_plus = 308.48168938921975
ke_x_minus = 0.10970547282120673
ke_x_plus = 0.10955964773652774
ke_y_minus = 0.11083234013625816
ke_y_plus = 0.10914898918971537
ke_z_minus = 0.11119577341505273
ke_z_plus = 0.11144844275158909

# k nabla^2 T
laplacian_T = (
    (T_x_minus + T_x_plus - 2*T) * dxinv**2 +
    (T_y_minus + T_y_plus - 2*T) * dyinv**2 +
    (T_z_minus + T_z_plus - 2*T) * dzinv**2
)

term1 = ke_variable * laplacian_T


# grad(k) grad(T)
gradk_gradT = (
    ((ke_x_plus - ke_x_minus)/2.0 * dxinv) *
    ((T_x_plus - T_x_minus)/2.0 * dxinv)

    +

    ((ke_y_plus - ke_y_minus)/2.0 * dyinv) *
    ((T_y_plus - T_y_minus)/2.0 * dyinv)

    +

    ((ke_z_plus - ke_z_minus)/2.0 * dzinv) *
    ((T_z_plus - T_z_minus)/2.0 * dzinv)
)


heat_flux_gradient_computed = term1 + gradk_gradT


print("k laplacian(T) =", term1)
print("grad(k)grad(T) =", gradk_gradT)
print("heat_flux_gradient computed manually =", heat_flux_gradient_computed)
