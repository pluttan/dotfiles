-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖎𝖑𝖊 nvim/lua/plugins/code/claudecode.lua ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
--  ⢰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷  pluttan@dotfiles
--  ⢸⡏⠉⣩⡉⠉⠉⠉⠉⠉⠉⢹⣿
--  ⢸⡇⠀⠙⢿⣦⠀⠀⠀⠀⠀⢸⣿  \file   nvim/lua/plugins/code/claudecode.lua
--  ⢸⡇⠀⢴⠟⠁⢠⣤⣤⣤⡄⢸⣿  \brief  Claude Code panel at the bottom; claudecode splits only left or right, Snacks places it
--  ⠸⣷⣶⣶⣶⣶⣶⣶⣶⣶⣶⣾⡿  \date   28.02.2026, 19.12.2026

return {
	"coder/claudecode.nvim",
	lazy = false,
	dependencies = {
		"folke/snacks.nvim",
	},
	opts = {
		terminal = {
			snacks_win_opts = {
				position = "bottom",
				height = 0.30,
				width = 0,
				wo = {
					winblend = 0,
					winhighlight = "Normal:Normal,NormalFloat:Normal,FloatBorder:Normal",
				},
			},
		},
		diff_opts = {
			auto_close_on_accept = true,
			vertical_split = false,
			show_diff = false,
		},
	},
	keys = {
		{ "<leader>ac", "<cmd>ClaudeCode<cr>", desc = "Toggle Claude" },
		{ "<leader>af", "<cmd>ClaudeCodeFocus<cr>", desc = "Focus Claude" },
		{ "<leader>ar", "<cmd>ClaudeCode --resume<cr>", desc = "Resume Claude" },
		{ "<leader>as", "<cmd>ClaudeCodeSend<cr>", mode = "v", desc = "Send to Claude" },
		{ "<leader>ab", "<cmd>ClaudeCodeAdd %<cr>", desc = "Add current buffer" },
		{ "<leader>aa", "<cmd>ClaudeCodeDiffAccept<cr>", desc = "Accept diff" },
		{ "<leader>ad", "<cmd>ClaudeCodeDiffDeny<cr>", desc = "Deny diff" },
	},
}

-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖎𝖑𝖊 nvim/lua/plugins/code/claudecode.lua ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
